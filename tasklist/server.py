"""HTTP server for the task list API and the static browser view."""

import ipaddress
import json
import socket
import sys
import threading
import traceback
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import SplitResult, unquote, urlsplit

from . import api
from .store import TaskStore

STATIC_DIR = Path(__file__).resolve().parent / "static"
_JSON_CONTENT_TYPE = "application/json; charset=utf-8"
_STATIC_CONTENT_TYPES = {
    ".css": "text/css; charset=utf-8",
    ".html": "text/html; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
}
_DEFAULT_STATIC_TYPE = "application/octet-stream"
_HARDENING_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
}
_LOOPBACK_HOSTNAMES = frozenset({"localhost", "127.0.0.1", "::1"})
_WILDCARD_HOSTS = frozenset({"", "0.0.0.0", "::"})


def _allowed_hostnames(bind_host: str) -> frozenset[str] | None:
    """Return the Host names served for a bound address, None for any."""
    address = bind_host.strip().strip("[]").strip().lower()
    # A wildcard bind serves other machines, so no Host can be ruled out.
    if address in _WILDCARD_HOSTS:
        return None
    if address == "localhost":
        return _LOOPBACK_HOSTNAMES
    try:
        loopback = ipaddress.ip_address(address).is_loopback
    except ValueError:
        loopback = False
    if loopback:
        return _LOOPBACK_HOSTNAMES | {address}
    return frozenset({address})


class TaskListServer(ThreadingHTTPServer):
    """Threaded HTTP server bound to one task store and static directory."""

    request_queue_size = 32
    max_connections = 128

    def __init__(
        self,
        server_address: tuple[str, int],
        store: TaskStore,
        static_dir: Path | None = None,
    ) -> None:
        self.store = store
        self.static_dir = static_dir if static_dir is not None else STATIC_DIR
        self._connection_slots = threading.BoundedSemaphore(
            self.max_connections
        )
        super().__init__(server_address, TaskListRequestHandler)
        self.allowed_hostnames = _allowed_hostnames(self.server_address[0])

    def process_request(
        self, request: socket.socket, client_address: tuple
    ) -> None:
        """Start a handler thread, or refuse when no slot is free."""
        if not self._connection_slots.acquire(blocking=False):
            self._refuse_connection(request)
            return
        started = False
        try:
            super().process_request(request, client_address)
            started = True
        finally:
            if not started:
                self._connection_slots.release()

    def process_request_thread(
        self, request: socket.socket, client_address: tuple
    ) -> None:
        """Serve one connection and free its slot when it ends."""
        try:
            super().process_request_thread(request, client_address)
        finally:
            self._connection_slots.release()

    def _refuse_connection(self, request: socket.socket) -> None:
        """Answer 503 JSON on a connection that found no free slot."""
        body = b'{"error": "Server busy"}'
        head = (
            "HTTP/1.0 503 Service Unavailable\r\n"
            f"Server: {TaskListRequestHandler.server_version}\r\n"
            "Content-Type: application/json; charset=utf-8\r\n"
            f"Content-Length: {len(body)}\r\n"
            "Cache-Control: no-store\r\n"
            "X-Content-Type-Options: nosniff\r\n"
            "X-Frame-Options: DENY\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        try:
            request.sendall(head.encode("ascii") + body)
        except OSError as exc:
            print(f"cannot refuse connection: {exc}", file=sys.stderr)
        finally:
            self.shutdown_request(request)


class TaskListRequestHandler(BaseHTTPRequestHandler):
    """Routes ``GET /api/tasks`` to the API and other GET paths to files.

    Nothing outside the static directory is ever served, request logging goes
    to stderr, and unexpected failures answer 500 with a JSON body. HEAD
    mirrors GET on static files, every other method answers a JSON error, and
    the Host header must name this server.
    """

    server: TaskListServer

    server_version = "TaskListServer/1.0"
    sys_version = ""
    timeout = 15
    _response_started = False

    def do_GET(self) -> None:
        self._handle_request("get")

    def do_POST(self) -> None:
        self._handle_other_method()

    def do_PUT(self) -> None:
        self._handle_other_method()

    def do_PATCH(self) -> None:
        self._handle_other_method()

    def do_DELETE(self) -> None:
        self._handle_other_method()

    def do_HEAD(self) -> None:
        self._handle_request("head")

    def do_OPTIONS(self) -> None:
        self._handle_other_method()

    def __getattr__(self, name: str) -> Callable[[], None]:
        """Answer any other HTTP method through the non-GET responder."""
        if name.startswith("do_"):
            return self._handle_other_method
        raise AttributeError(name)

    def _handle_other_method(self) -> None:
        """Answer 405 for the API path and 404 everywhere else."""
        self._handle_request("other")

    def _handle_request(self, kind: str) -> None:
        """Route one request: API, static file, or JSON error."""
        self._response_started = False
        try:
            parsed = self._accept_request()
            if parsed is None:
                return
            if parsed.path == "/api/tasks":
                if kind == "get":
                    status, headers, body = api.list_tasks(
                        parsed.query, store=self.server.store
                    )
                    self._send(status, headers, body)
                else:
                    self._send_json_error(
                        405, "Method not allowed", {"Allow": "GET"}
                    )
            elif kind == "other":
                self._send_json_error(404, "Not found")
            else:
                self._serve_static(parsed.path)
        except Exception:
            self._handle_failure()

    def _accept_request(self) -> SplitResult | None:
        """Parse the request target and the Host, or answer 400 or 403."""
        try:
            parsed = urlsplit(self.path)
        except ValueError:
            self._send_json_error(400, "Malformed request target")
            return None
        if not self._host_allowed():
            self._send_json_error(403, "Forbidden")
            return None
        return parsed

    def _host_allowed(self) -> bool:
        """Answer whether the Host header, if sent, names this server."""
        allowed = self.server.allowed_hostnames
        if allowed is None:
            return True
        headers = self.headers
        value = headers.get("Host") if headers is not None else None
        if value is None:
            return True
        try:
            parsed = urlsplit(f"//{value}")
            port = parsed.port
        except ValueError:
            return False
        if parsed.hostname is None or parsed.hostname not in allowed:
            return False
        return port is None or port == self.server.server_address[1]

    def _serve_static(self, path: str) -> None:
        """Serve a file under the static directory, or answer 404."""
        relative = unquote(path)
        if relative == "/":
            relative = "/index.html"
        if "\x00" in relative:
            self._send_json_error(404, "Not found")
            return
        body: bytes | None = None
        content_type = _DEFAULT_STATIC_TYPE
        try:
            static_root = self.server.static_dir.resolve()
            candidate = (static_root / relative.lstrip("/")).resolve()
            if (
                candidate.is_relative_to(static_root)
                and candidate.is_file()
            ):
                body = candidate.read_bytes()
                content_type = _STATIC_CONTENT_TYPES.get(
                    candidate.suffix.lower(), _DEFAULT_STATIC_TYPE
                )
        except OSError:
            body = None
        if body is None:
            self._send_json_error(404, "Not found")
            return
        self._send(200, {"Content-Type": content_type}, body)

    def _handle_failure(self) -> None:
        """Log the failure to stderr and answer 500 with no detail."""
        self.log_error(
            "unhandled error for %s %s:\n%s",
            self.command,
            self.path,
            traceback.format_exc(),
        )
        if self._response_started:
            self.close_connection = True
            return
        try:
            self._send_json_error(500, "Internal server error")
        except OSError as exc:
            self.log_error("cannot send error response: %s", exc)

    def _send_json_error(
        self,
        status: int,
        message: str,
        extra_headers: dict[str, str] | None = None,
    ) -> None:
        headers = {"Content-Type": _JSON_CONTENT_TYPE}
        if extra_headers:
            headers.update(extra_headers)
        body = json.dumps({"error": message}).encode("utf-8")
        self._send(status, headers, body)

    def _send(self, status: int, headers: dict[str, str], body: bytes) -> None:
        outgoing = dict(_HARDENING_HEADERS)
        if headers.get("Content-Type", "").startswith("application/json"):
            outgoing["Cache-Control"] = "no-store"
        outgoing.update(headers)
        self._response_started = True
        self.send_response(status)
        for name, value in outgoing.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)
