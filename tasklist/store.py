"""Read-only task store backed by a JSON file."""

import json
from pathlib import Path
from typing import Any

from .query import PRIORITY_RANK, STATUS_RANK

DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "data" / "tasks.json"

_REQUIRED_FIELDS = (
    "id",
    "title",
    "description",
    "created_at",
    "due_date",
    "priority",
    "status",
)
_STRING_FIELDS = ("title", "description", "created_at")
_SCALAR_TYPES = (str, int, float, bool, type(None))


def _json_type(value: Any) -> str:
    """Return the JSON type name of a decoded value."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    return "object"


def _record_problem(record: dict[str, Any]) -> str | None:
    """Return the first schema violation in ``record``, or ``None``.

    The query pipeline indexes the seven required fields unguarded and
    ranks the ``priority`` and ``status`` enumerations, so a record is
    accepted only when all seven fields are present, every value is scalar
    and each typed field holds a value the pipeline can use.
    """
    for field in _REQUIRED_FIELDS:
        if field not in record:
            return f"is missing the required field {field!r}"
    for field, value in record.items():
        if not isinstance(value, _SCALAR_TYPES):
            return (
                f"field {field!r} must be a scalar value, "
                f"got {_json_type(value)}"
            )
    identifier = record["id"]
    if isinstance(identifier, bool) or not isinstance(identifier, int):
        return (
            f"field 'id' must be an integer, "
            f"got {_json_type(identifier)}"
        )
    for field in _STRING_FIELDS:
        if not isinstance(record[field], str):
            return (
                f"field {field!r} must be a string, "
                f"got {_json_type(record[field])}"
            )
    due_date = record["due_date"]
    if due_date is not None and not isinstance(due_date, str):
        return (
            f"field 'due_date' must be a string or null, "
            f"got {_json_type(due_date)}"
        )
    priority = record["priority"]
    if not isinstance(priority, str) or priority not in PRIORITY_RANK:
        return (
            f"field 'priority' must be one of {', '.join(PRIORITY_RANK)}, "
            f"got {priority!r}"
        )
    status = record["status"]
    if not isinstance(status, str) or status not in STATUS_RANK:
        return (
            f"field 'status' must be one of {', '.join(STATUS_RANK)}, "
            f"got {status!r}"
        )
    return None


class TaskStore:
    """Holds the task records loaded from a JSON file.

    The file is read once at construction time and every record is
    validated against the task schema there; every record handed out is a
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
            problem = _record_problem(record)
            if problem is not None:
                raise ValueError(
                    f"task data file {self._path} entry at index {index} "
                    f"{problem}"
                )
        return data

    def list_tasks(self) -> list[dict[str, Any]]:
        """Return all stored task records as fresh dictionaries."""
        return [dict(record) for record in self._tasks]
