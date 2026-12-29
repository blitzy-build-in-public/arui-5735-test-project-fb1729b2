# 1. Status

The project now runs a task list. `python3 -B -m tasklist --host 127.0.0.1 --port 8000` starts a standard-library HTTP server whose `GET /api/tasks` endpoint pages, searches and sorts 45 stored tasks and returns the matching total in the `X-Total-Count` response header, and whose root path serves a browser view with a 300 ms debounced search bar, an eight-option sort dropdown and two illustrated empty states. The original deliverable is unchanged: `python3 Welocme.js` still writes `Welcome to Blitzy` as one newline-terminated line. All four items of the refinement request are complete, as is the welcome line, and the planned work stands at 95.4% of its engineering hours. Before it runs in production a person has to review the delivery and merge the branch, and move one untracked directory of browser captures out of the checkout.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'pie1': '#5B39F3', 'pie2': '#FFFFFF', 'pieStrokeColor': '#B23AF2', 'pieOuterStrokeColor': '#B23AF2'}}}%%
pie title Project Completion: 95.4%
    "Completed Work (72h)" : 72
    "Remaining Work (3.5h)" : 3.5
```

| Complete | Remaining | Tests passing | Blocking |
|---|---|---|---|
| 95.4% (72h) | 3.5h | No tests — 104 of 104 acceptance checks pass | 1 |

The hours are what an engineer working with an AI coding assistant would need, with testing, review and corrections included.

The project ships no test suite: the agreed file set excludes `tests/`, and `python3 -B -m pytest --collect-only` collects 0 tests. The 104 checks behind this guide were run for it against the delivered tree — 5 build checks, 91 HTTP and API checks and 8 browser checks — and all 104 passed.

One task blocks release: a person has to review the delivered work against the four requirements and the plan, decide the choices the divergence section sets out, and merge the branch. Nothing has to be installed, configured, connected or deployed for any of this to run.

The plan names no milestone beyond this delivery; the capabilities below are listed in the order they were built.

# 2. Work Completed

Six capabilities are delivered and working. The first is the welcome line the original request asked for; the other five are the task list application that hosts the four refinements, and each rests on code and on runs a reader can repeat.

| Capability | Status | Hours | Proven by | Not covered |
|---|---|---|---|---|
| Welcome line printed by `python3 Welocme.js` | Complete | 3 | The command exits 0, writes exactly 18 bytes to stdout (`Welcome to Blitzy` plus one newline) and nothing to stderr, and the source compiles (`Welocme.js:1`) | macOS, Windows and CPython 3.9–3.12: the file has run on Linux with CPython 3.13.18 only |
| Task list application: HTTP server, JSON task store, CLI and browser view shell | Complete | 40 | `GET /api/tasks` answers and the view is served from `tasklist/static/`; 14 invalid parameter forms each answer HTTP 400 with a JSON `{"error"}` body and no total header; non-GET methods answer 405 with `Allow: GET`; six traversal and over-long paths answer 404 with no file content; a malformed data file exits 1 with one `error:` line; `nosniff`, `X-Frame-Options: DENY` and `Cache-Control: no-store` are present; the grid does not overflow at 897, 960 or 1280 px; 91 HTTP checks and 8 browser checks passed (`tasklist/server.py`, `tasklist/store.py`, `tasklist/query.py`, `tasklist/__main__.py`, `tasklist/static/styles.css`) | A `--host 0.0.0.0` bind skips the Host allow-list by design (`tasklist/server.py:37`), and a request line longer than 65536 bytes is answered by the standard library's HTML 414 before the handler runs |
| Server-side pagination of the task list API and the total-count header | Complete | 8 | Page 1 returns 20 items of 45 with `X-Total-Count: 45` and `total: 45`; `page=2&limit=10` returns 10 items; `page=4` returns 200 with an empty `items` array and the true header; `limit=100` returns 45; invalid `page` and `limit` forms return HTTP 400 (`tasklist/query.py:100-138`, `tasklist/api.py:21-36`) | The view requests only page 1 at the default limit and shows no pagination controls, so tasks 21–45 of 45 cannot be reached from the screen (`tasklist/static/app.js:30-38`) |
| Search over title and description with the debounced search bar | Complete | 6 | `q=onboarding` returns the 8 title matches and `q=budget` the 6 description matches, case-insensitively and before pagination (`q=and` totals 27 on every page); a ten-keystroke burst issued exactly one request 300.4 ms after the last keystroke, and clearing the box issued one request carrying no `q` (`tasklist/query.py:63-75`, `tasklist/static/components/search-bar.js`, `tasklist/static/app.js`) | A burst faster than about 200 ms per keystroke could not be reproduced through the browser automation used here; the same debounce was measured at sub-millisecond key spacing during delivery |
| Sorting by creation date, due date, priority and status in both directions through one dropdown | Complete | 7 | All eight field-and-direction combinations over the 45 records matched an independently computed ordering; priority follows low, medium, high, urgent and status follows todo, in progress, done; tasks with no due date sort last in both directions; equal keys break on `id` ascending; the single `<select>` carries eight options in order and each change issued one request (`tasklist/query.py:78-97`, `tasklist/static/components/sort-dropdown.js`) | Nothing |
| Empty-state illustrations | Complete | 8 | An active search that matches nothing renders `No tasks match "zzzznomatch"` beside a magnifier illustration, and an empty store renders `No tasks yet` beside a clipboard illustration; both are inline SVG drawn at 160 by 120 pixels and labelled as images, with the column header and row list hidden (`tasklist/static/components/empty-state.js`, `tasklist/static/app.js:134-164`) | The disabled styling of the search and sort controls is delivered but nothing in the view disables them (`tasklist/static/styles.css:104-110`) |

The row hours are the completed hours of each capability and come to the 72h shown in Status. Twenty-one requirements were recorded against the plan and the refinement request, and each is met by the code as it now stands; the welcome-line capability is the original request, and the other five carry the four refinements together with the server, store, CLI and view they run on.

# 3. Work Remaining

| Task | Why it matters | Priority | Hours | Blocks release |
|---|---|---|---|---|
| Review the branch against the four refinement items and the plan, decide the choices the divergence section leaves open (`README.md`, the page-1-only view, the single eight-option dropdown, zero-padded page and limit values), and merge it | Nothing is released until a person has read the delivery against what was asked; until then the branch is unreviewed and unmerged | Medium | 3 | Yes |
| Move or delete the untracked `blitzy/screenshots/` directory before merging — 79 PNGs, 15 MB of browser captures | It sits inside the checkout, so `git add -A` would commit 15 MB of evidence no requirement asks for | Low | 0.5 | No |
| Run `python3 Welocme.js` on macOS, Windows and CPython 3.9–3.12 to confirm the portability the plan claims | The plan states the line prints on any CPython 3.x on Linux, macOS and Windows; only Linux with CPython 3.13.18 has run it | Low | — | No |
| Write an automated test suite for the `tasklist` package | The delivery ships no tests — the agreed file set excludes `tests/` — so the 104 checks behind this guide were throwaway harnesses that a future change would have to rebuild | Low | — | No |

A dash marks work outside the plan, which does not count toward completion.

Nothing else stands between the delivery and production. The project needs no configuration file, environment variable, secret, database, service or container: `python3 -B -m tasklist --host 127.0.0.1 --port 8000` is the whole of its operation, and the browser view is the address it prints.

# 4. Divergences

| Plan or rule said | Delivered | Why | Action |
|---|---|---|---|
| The product is a runnable single-file script, not a web application, an API or a command-line tool with options, holding no data and rendering no user interface (plan sections 0.1.3, 0.3.2, 0.6.2–0.6.4) | A task list application beside the script: `tasklist/server.py`, `tasklist/api.py`, `tasklist/store.py`, `tasklist/data/tasks.json`, `tasklist/static/index.html` | The refinement request asks for a task list API endpoint and a task list view, which the repository did not hold | None needed — the refinement request requires it; the review decides whether the application stays |
| Nothing above module level, and no argument parsing or input handling (plan sections 0.1.1 NFR-1 and 0.8.2) | Modules, classes, functions, docstrings, the `--host`, `--port` and `--data` options and query-parameter validation in the new package (`tasklist/__main__.py:40-64`, `tasklist/query.py:41-60`); `Welocme.js` keeps its single statement | Pagination, search, sorting and the 400 validation need them | None needed — the refinement request requires it for the new package only |
| Output identical on every invocation, independent of arguments, input, environment and time (plan section 0.1.1 NFR-2) | `GET /api/tasks` answers differently for different query parameters and stored data (`tasklist/api.py:21-36`) | The request has page, limit, q, sort and order shape the response | None needed — `python3 Welocme.js` still writes the same 18 bytes on every run |
| Standard output identical on every invocation, independent of environment (plan section 0.1.1 NFR-2, applied to `Welocme.js`) | The bytes follow the interpreter's text-stream encoding: with `PYTHONIOENCODING=utf-16` the same command writes 36 bytes instead of the 18-byte ASCII line (`Welocme.js:1`) | CPython re-encodes standard output when the caller sets that variable; the only alternative, writing bytes to `sys.stdout.buffer`, would depart from the single `print` statement the plan fixes (plan section 0.6.1) | None needed — the text printed is unchanged, and any Python `print` behaves the same under a caller-forced encoding |
| A run exits with status 0 and writes nothing to standard error (plan section 0.1.1 NFR-4) | When standard output cannot take the line: a closed pipe exits 120 and writes 82 bytes — `Exception ignored on flushing sys.stdout` and `BrokenPipeError` — to standard error, and a closed descriptor 1 exits 0 having printed nothing (`Welocme.js:1`) | The plan deliberately declines error handling on the inherited standard output (plan section 0.12.1) | None needed — the plan sanctions it; add handling only if the output will be piped to a reader that closes early |
| There is no failure path to handle (plan section 0.12.1) | An invalid `page`, `limit`, `sort` or `order` answers HTTP 400 with a JSON `{"error": …}` body, unknown parameters are ignored, and malformed input never yields a 500 or a traceback (`tasklist/query.py:109-152`, `tasklist/server.py:184-197`) | The endpoint now takes caller input | None needed — the refinement request requires it; `Welocme.js` keeps its no-error-handling shape |
| The repository holds `Welocme.js` alone, and `README.md` is listed among the deliberately absent paths (plan section 0.7.1) | Thirteen files under `tasklist/`, and a pre-existing `README.md` of 52 bytes at the repository root (`README.md`) | The `tasklist/` tree is what the refinement request needs; `README.md` predates the delivery — present in the initial commit `9e15f92` and unchanged since | Decide at review whether `README.md` stays; nothing else is needed |
| Server-side pagination with a default of 20 items per page and the total count in the response headers (refinement request, item 1) | Delivered on the endpoint, but the view requests only page 1 at the default 20 and offers no pagination controls (`tasklist/static/app.js:30-38`, `tasklist/static/index.html:14-33`) | The request names the endpoint, its two parameters, the default page size and the response header, and asks for no pagination control | Decide at review whether the view should page; controls would be a new feature the request does not ask for |
| Ascending and descending order "via a dropdown" (refinement request, item 3) | One `<select>` carrying eight options — the four fields crossed with the two directions (`tasklist/static/components/sort-dropdown.js:3-12`) | The wording names one control, and four fields in two orders is eight choices | None needed; a reviewer who wants separate field and direction controls decides that at review |
| Empty state illustrations (refinement request, item 4) | Inline SVG artwork drawn by the component, with no image file in the repository (`tasklist/static/components/empty-state.js:56-149`) | Neither the repository nor the request supplies image assets | None needed |
| `page` and `limit` are integers and anything else answers HTTP 400 (refinement request, item 1) | Python-only numerals and non-ASCII digits such as `1_0`, `+2` and Arabic-Indic digits are rejected, but zero-padded digit strings such as `01` and `0002` are accepted (`tasklist/query.py:123-137`) | Chosen during the delivery as the reading that never returns a wrong count or a wrong page | Decide at review whether zero-padded values should also be rejected |

The eleven rows above are every departure the evidence supports. Four of them — `README.md`, the page-1-only view, the single dropdown and the zero-padding question — leave a choice to a person, and the review task in Work Remaining carries those decisions. The rest is settled by design rather than left open: a `--host 0.0.0.0` bind skips the Host allow-list on purpose, a request line over 65536 bytes is rejected by the standard library before the application runs, and the two documents under `blitzy/documentation/` predate this work and are unmodified.

# 5. Run It

Only a Python 3 interpreter has to be present, and CPython 3.13.18 is what `python3` resolves to on this machine. Nothing is installed: the application imports the standard library only, and the project declares no dependency, manifest or lock file. No environment variable or secret has to be set — the three command-line options `--host`, `--port` and `--data` are the whole configuration. `Welocme.js` is Python despite its `.js` name: run it with `python3`, never `node`.

Run each command from the repository root, in this order. The fourth starts a server and keeps serving until you stop it with Ctrl-C, so give it its own terminal and run the rest against it.

```bash
python3 --version
```

```bash
python3 Welocme.js
```

```bash
python3 -c "import subprocess,sys; p=subprocess.run(['python3','Welocme.js'],capture_output=True); sys.exit(0 if (p.returncode==0 and p.stdout==b'Welcome to Blitzy\n' and p.stderr==b'') else 1)"
```

```bash
python3 -B -m tasklist --host 127.0.0.1 --port 8000
```

```bash
curl -sD - -o /dev/null "http://127.0.0.1:8000/api/tasks"
```

```bash
curl -s "http://127.0.0.1:8000/api/tasks?page=2&limit=10&sort=priority&order=desc"
```

```bash
curl -s "http://127.0.0.1:8000/api/tasks?q=onboarding"
```

```bash
curl -s -o /dev/null -w '%{http_code}\n' "http://127.0.0.1:8000/api/tasks?limit=101"
```

```bash
curl -s -o /dev/null -w '%{http_code} %{content_type}\n' "http://127.0.0.1:8000/"
```

```bash
python3 -B -m pytest --collect-only -q -p no:cacheprovider
```

The first prints `Python 3.13.18`; the second prints `Welcome to Blitzy` and exits 0; the third prints nothing and exits 0, asserting the exit status, the 18-byte stdout and the empty stderr together. The fourth prints `http://127.0.0.1:8000` on standard error and serves both `GET /api/tasks` and the browser view — open `http://127.0.0.1:8000/` in a browser to use the task list, and `python3 -B -m tasklist --help` lists `--host`, `--port` and `--data` (the last points at another JSON task file). The fifth prints the response headers, among them `X-Total-Count: 45`, `Content-Type: application/json; charset=utf-8` and the hardening headers. The sixth prints a JSON object holding page 2 at ten items per page in descending priority order. The seventh prints the JSON holding the eight title matches for `onboarding`. The eighth prints `400`; call the same URL without discarding the body and it returns `{"error": "query parameter 'limit' must be between 1 and 100"}`. The ninth prints `200 text/html; charset=utf-8`. The tenth reports `no tests collected` and exits 5: the project ships no test suite, so the acceptance evidence is the gate in the third command together with the HTTP, static and browser checks described in Work Completed.

All of these exited as described when run for this guide, and none of them writes anything into the repository. The `-B` flag keeps Python from creating `__pycache__`, which matters because the repository has no `.gitignore`.

If you run the script or the server with another interpreter on this machine, `/usr/bin/python3.14` writes 297 bytes of unrelated startup noise to standard error for any script it runs; the `python3` on the path writes nothing.
