"""HTTP server for the task list API and the static browser view."""

import json
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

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


class TaskListServer(ThreadingHTTPServer):
    """Threaded HTTP server bound to one task store and static directory."""

    def __init__(
        self,
        server_address: tuple[str, int],
        store: TaskStore,
        static_dir: Path | None = None,
    ) -> None:
        self.store = store
        self.static_dir = static_dir if static_dir is not None else STATIC_DIR
        super().__init__(server_address, TaskListRequestHandler)


class TaskListRequestHandler(BaseHTTPRequestHandler):
    """Routes ``GET /api/tasks`` to the API and other GET paths to files.

    Nothing outside the static directory is ever served, request logging goes
    to stderr, and unexpected failures answer 500 with a JSON body.
    """

    server: TaskListServer

    server_version = "TaskListServer/1.0"
    sys_version = ""

    def do_GET(self) -> None:
        self._handle_get()

    def do_POST(self) -> None:
        self._handle_other_method()

    def do_PUT(self) -> None:
        self._handle_other_method()

    def do_PATCH(self) -> None:
        self._handle_other_method()

    def do_DELETE(self) -> None:
        self._handle_other_method()

    def do_HEAD(self) -> None:
        self._handle_other_method()

    def do_OPTIONS(self) -> None:
        self._handle_other_method()

    def _handle_get(self) -> None:
        try:
            parsed = urlsplit(self.path)
            if parsed.path == "/api/tasks":
                status, headers, body = api.list_tasks(
                    parsed.query, store=self.server.store
                )
                self._send(status, headers, body)
            else:
                self._serve_static(parsed.path)
        except Exception:
            self._handle_failure()

    def _handle_other_method(self) -> None:
        """Answer 405 for the API path and 404 everywhere else."""
        try:
            if urlsplit(self.path).path == "/api/tasks":
                self._send_json_error(
                    405, "Method not allowed", {"Allow": "GET"}
                )
            else:
                self._send_json_error(404, "Not found")
        except Exception:
            self._handle_failure()

    def _serve_static(self, path: str) -> None:
        """Serve a file under the static directory, or answer 404."""
        static_root = self.server.static_dir.resolve()
        relative = unquote(path)
        if relative == "/":
            relative = "/index.html"
        if "\x00" in relative:
            self._send_json_error(404, "Not found")
            return
        candidate = (static_root / relative.lstrip("/")).resolve()
        if not (candidate.is_relative_to(static_root) and candidate.is_file()):
            self._send_json_error(404, "Not found")
            return
        content_type = _STATIC_CONTENT_TYPES.get(
            candidate.suffix.lower(), _DEFAULT_STATIC_TYPE
        )
        self._send(200, {"Content-Type": content_type}, candidate.read_bytes())

    def _handle_failure(self) -> None:
        """Log the failure to stderr and answer 500 with no detail."""
        self.log_error(
            "unhandled error for %s %s:\n%s",
            self.command,
            self.path,
            traceback.format_exc(),
        )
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
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body and self.command != "HEAD":
            self.wfile.write(body)
