"""Command-line entry point: serve the task list API and static view."""

import argparse
import contextlib
import sys
from collections.abc import Sequence
from pathlib import Path

from .server import TaskListServer
from .store import DEFAULT_DATA_PATH, TaskStore


def main(argv: Sequence[str] | None = None) -> int:
    """Run the HTTP server until interrupted and return the exit status."""
    args = _parse_args(argv)
    data_path = Path(args.data) if args.data is not None else DEFAULT_DATA_PATH
    try:
        store = TaskStore(data_path)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        server = TaskListServer((args.host, args.port), store)
    except (OSError, OverflowError) as exc:
        print(
            f"error: cannot bind {args.host}:{args.port}: {exc}",
            file=sys.stderr,
        )
        return 1
    host, port = server.server_address[:2]
    print(f"http://{host}:{port}", file=sys.stderr, flush=True)
    try:
        with contextlib.suppress(KeyboardInterrupt):
            server.serve_forever()
    finally:
        server.server_close()
    return 0


def _parse_args(argv: Sequence[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="python3 -m tasklist",
        description="Serve the task list API and static view.",
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
        help="address to bind (default: %(default)s)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="TCP port to bind (default: %(default)s)",
    )
    parser.add_argument(
        "--data",
        default=None,
        help=(
            "task data file (default: the package's own data/tasks.json; "
            "a given path is resolved from the current directory)"
        ),
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    raise SystemExit(main())
