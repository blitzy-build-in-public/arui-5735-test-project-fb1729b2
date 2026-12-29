"""HTTP task list API: one JSON list endpoint over the query pipeline."""

import json

from . import query
from .store import DEFAULT_DATA_PATH, TaskStore

_CONTENT_TYPE = "application/json; charset=utf-8"


def list_tasks(
    query_string: str, store: TaskStore | None = None
) -> tuple[int, dict[str, str], bytes]:
    """Answer a ``GET /api/tasks`` request.

    Returns the HTTP status, the response headers and the encoded JSON body.
    An invalid query parameter answers 400 with an error body and no
    total-count header. When ``store`` is omitted the bundled task data file
    is read.
    """
    try:
        params = query.parse_params(query_string)
    except query.QueryError as exc:
        return _error(400, str(exc))
    active_store = store if store is not None else TaskStore(DEFAULT_DATA_PATH)
    matched = query.apply_search(active_store.list_tasks(), params.q)
    ordered = query.apply_sort(matched, params.sort, params.order)
    items, total = query.paginate(ordered, params.page, params.limit)
    headers = {"Content-Type": _CONTENT_TYPE, "X-Total-Count": str(total)}
    body = {
        "items": items,
        "page": params.page,
        "limit": params.limit,
        "total": total,
    }
    return 200, headers, _encode(body)


def _error(status: int, message: str) -> tuple[int, dict[str, str], bytes]:
    return status, {"Content-Type": _CONTENT_TYPE}, _encode({"error": message})


def _encode(payload: dict[str, object]) -> bytes:
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")
