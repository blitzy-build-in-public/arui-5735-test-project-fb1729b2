"""Pure query pipeline: parameter parsing, search, sorting and pagination."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any
from urllib.parse import parse_qsl

DEFAULT_PAGE = 1
DEFAULT_LIMIT = 20
MAX_LIMIT = 100
DEFAULT_SORT = "created_at"
DEFAULT_ORDER = "asc"
SORT_FIELDS = ("created_at", "due_date", "priority", "status")
ORDERS = ("asc", "desc")
PRIORITY_RANK = {"low": 1, "medium": 2, "high": 3, "urgent": 4}
STATUS_RANK = {"todo": 1, "in_progress": 2, "done": 3}

_SORT_KEYS: dict[str, Callable[[dict[str, Any]], Any]] = {
    "created_at": lambda task: task["created_at"],
    "due_date": lambda task: task["due_date"],
    "priority": lambda task: PRIORITY_RANK[task["priority"]],
    "status": lambda task: STATUS_RANK[task["status"]],
}


class QueryError(ValueError):
    """Raised when a query parameter is malformed or out of range."""


@dataclass(frozen=True)
class QueryParams:
    """Validated parameters for one task list request."""

    page: int
    limit: int
    sort: str
    order: str
    q: str | None


def parse_params(query_string: str) -> QueryParams:
    """Parse a raw query string into validated parameters.

    Unknown parameters are ignored; a leading ``?`` is tolerated.
    """
    if query_string.startswith("?"):
        query_string = query_string[1:]
    raw = dict(parse_qsl(query_string, keep_blank_values=True))
    q = None
    if "q" in raw:
        q = raw["q"].strip() or None
    return QueryParams(
        page=_parse_int(raw, "page", DEFAULT_PAGE, minimum=1),
        limit=_parse_int(
            raw, "limit", DEFAULT_LIMIT, minimum=1, maximum=MAX_LIMIT
        ),
        sort=_parse_choice(raw, "sort", DEFAULT_SORT, SORT_FIELDS),
        order=_parse_choice(raw, "order", DEFAULT_ORDER, ORDERS),
        q=q,
    )


def apply_search(
    tasks: list[dict[str, Any]], q: str | None
) -> list[dict[str, Any]]:
    """Filter tasks by a case-insensitive substring of title or description."""
    if q is None:
        return tasks
    needle = q.lower()
    return [
        task
        for task in tasks
        if needle in task["title"].lower()
        or needle in task["description"].lower()
    ]


def apply_sort(
    tasks: list[dict[str, Any]], sort: str, order: str
) -> list[dict[str, Any]]:
    """Return a new list ordered by ``sort`` in ``order``.

    Tasks without a due date always sort last, and ties break on ``id``
    ascending in both directions.
    """
    if sort not in SORT_FIELDS:
        raise ValueError(f"unknown sort field {sort!r}")
    if order not in ORDERS:
        raise ValueError(f"unknown sort order {order!r}")
    descending = order == "desc"
    key = _SORT_KEYS[sort]
    if sort == "due_date":
        dated = [task for task in tasks if task["due_date"] is not None]
        undated = [task for task in tasks if task["due_date"] is None]
        ordered = _sorted_by_key(dated, key, descending)
        return ordered + sorted(undated, key=lambda task: task["id"])
    return _sorted_by_key(tasks, key, descending)


def paginate(
    tasks: list[dict[str, Any]], page: int, limit: int
) -> tuple[list[dict[str, Any]], int]:
    """Return the slice for ``page`` and the total count before slicing."""
    total = len(tasks)
    start = (page - 1) * limit
    return tasks[start:start + limit], total


def _parse_int(
    params: dict[str, str],
    name: str,
    default: int,
    minimum: int,
    maximum: int | None = None,
) -> int:
    raw = params.get(name)
    if raw is None:
        return default
    message = (
        f"query parameter {name!r} must be an integer written as "
        f"ASCII decimal digits"
    )
    if not (raw.isascii() and raw.isdigit()):
        raise QueryError(message)
    try:
        value = int(raw)
    except ValueError:
        raise QueryError(message) from None
    if value < minimum or (maximum is not None and value > maximum):
        if maximum is None:
            raise QueryError(
                f"query parameter {name!r} must be at least {minimum}"
            )
        raise QueryError(
            f"query parameter {name!r} must be between {minimum} and "
            f"{maximum}"
        )
    return value


def _parse_choice(
    params: dict[str, str], name: str, default: str, choices: tuple[str, ...]
) -> str:
    raw = params.get(name)
    if raw is None:
        return default
    if raw not in choices:
        allowed = ", ".join(choices)
        raise QueryError(
            f"query parameter {name!r} must be one of {allowed}"
        )
    return raw


def _sorted_by_key(
    tasks: list[dict[str, Any]],
    key: Callable[[dict[str, Any]], Any],
    descending: bool,
) -> list[dict[str, Any]]:
    """Sort by ``key`` in the given direction, breaking ties on ``id``."""
    by_id = sorted(tasks, key=lambda task: task["id"])
    return sorted(by_id, key=key, reverse=descending)
