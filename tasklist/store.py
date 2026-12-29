"""Read-only task store backed by a JSON file."""

import json
from pathlib import Path
from typing import Any

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "data" / "tasks.json"


class TaskStore:
    """Holds the task records loaded from a JSON file.

    The file is read once at construction time; every record handed out is a
    fresh copy, so a caller cannot alter what the store will serve next.
    """

    def __init__(self, path: str | Path) -> None:
        self._path = Path(path)
        self._tasks = self._load()

    def _load(self) -> list[dict[str, Any]]:
        try:
            raw = self._path.read_text(encoding="utf-8")
        except OSError as exc:
            raise ValueError(
                f"cannot read task data file {self._path}: {exc}"
            ) from exc
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"task data file {self._path} is not valid JSON: {exc}"
            ) from exc
        if not isinstance(data, list):
            raise ValueError(
                f"task data file {self._path} must contain "
                "a top-level JSON array"
            )
        for index, record in enumerate(data):
            if not isinstance(record, dict):
                raise ValueError(
                    f"task data file {self._path} entry at index {index} "
                    "must be a JSON object"
                )
        return data

    def list_tasks(self) -> list[dict[str, Any]]:
        """Return all stored task records as fresh dictionaries."""
        return [dict(record) for record in self._tasks]
