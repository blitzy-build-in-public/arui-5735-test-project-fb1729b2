// Task list view: fetches tasks from the API and renders the rows.

import { createEmptyState } from "./components/empty-state.js";
import { createSearchBar } from "./components/search-bar.js";
import { createSortDropdown } from "./components/sort-dropdown.js";

const API_PATH = "/api/tasks";
const TOTAL_COUNT_HEADER = "X-Total-Count";

const state = { q: "", sort: "created_at", order: "asc" };

const elements = {
  searchBar: document.getElementById("search-bar"),
  sortDropdown: document.getElementById("sort-dropdown"),
  resultCount: document.getElementById("result-count"),
  listHead: document.querySelector(".task-list__head"),
  taskList: document.getElementById("task-list"),
  listMessage: document.getElementById("list-message"),
};

let latestRequest = 0;

/**
 * Build the query string for the current view state.
 *
 * Page and limit are left to the server's defaults.
 *
 * @returns {string} Encoded query string without the leading "?".
 */
function buildQuery() {
  const params = new URLSearchParams();
  params.set("sort", state.sort);
  params.set("order", state.order);
  if (state.q !== "") {
    params.set("q", state.q);
  }
  return params.toString();
}

/**
 * Tell whether an item of the response's `items` array can be rendered.
 *
 * @param {unknown} value Item from the parsed response body.
 * @returns {boolean} True when the item is a non-null plain object.
 */
function isTaskRecord(value) {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

/**
 * Request the tasks for the current view state.
 *
 * A failure, a non-OK status and a malformed body are reported as an `error`
 * message so the view can show it instead of an empty list.
 *
 * @returns {Promise<{ items: object[], total: number } | { error: string }>}
 */
async function requestTasks() {
  let response;
  try {
    response = await fetch(`${API_PATH}?${buildQuery()}`, { cache: "no-store" });
  } catch {
    return {
      error:
        "Could not reach the task API. Check that the server is running and try again.",
    };
  }
  if (!response.ok) {
    return { error: `Could not load tasks (HTTP ${response.status}). Try again.` };
  }
  let payload;
  try {
    payload = await response.json();
  } catch {
    return { error: "Could not read the task response from the server." };
  }
  if (
    payload === null ||
    typeof payload !== "object" ||
    !Array.isArray(payload.items) ||
    !payload.items.every(isTaskRecord)
  ) {
    return { error: "Could not read the task response from the server." };
  }
  return { items: payload.items, total: readTotal(response, payload) };
}

/**
 * Read the total count, preferring the response header over the body.
 *
 * @param {Response} response Response carrying the `X-Total-Count` header.
 * @param {{ total?: unknown, items: object[] }} payload Parsed JSON body.
 * @returns {number} The total number of matching tasks.
 */
function readTotal(response, payload) {
  const header = Number.parseInt(
    response.headers.get(TOTAL_COUNT_HEADER) ?? "",
    10
  );
  if (Number.isInteger(header) && header >= 0) {
    return header;
  }
  if (Number.isInteger(payload.total) && payload.total >= 0) {
    return payload.total;
  }
  return payload.items.length;
}

/**
 * Fetch the tasks for the current view state and render the outcome.
 *
 * Only the newest request renders, so a slow response to an earlier search
 * cannot overwrite the results of a later one.
 */
async function fetchTasks() {
  const requestId = ++latestRequest;
  const outcome = await requestTasks();
  if (requestId !== latestRequest) {
    return;
  }
  if (outcome.error !== undefined) {
    renderFailure(outcome.error);
    return;
  }
  renderTasks(outcome.items, outcome.total);
}

/**
 * Render a page of tasks, or the empty state when the page holds no rows.
 *
 * @param {object[]} tasks Task records to show, in server order.
 * @param {number} total Total number of matching tasks on the server.
 */
function renderTasks(tasks, total) {
  const hasRows = tasks.length > 0;
  elements.taskList.replaceChildren(...tasks.map(createTaskRow));
  elements.taskList.hidden = !hasRows;
  elements.listHead.hidden = !hasRows;
  elements.listMessage.replaceChildren();
  if (!hasRows) {
    renderEmptyState(elements.listMessage, { query: state.q });
  }
  elements.resultCount.textContent = formatCount(tasks.length, total);
}

/**
 * Render the illustrated empty state shown when the task list has no rows.
 *
 * An active search that matched nothing gets its own illustration and names
 * the search term; an empty task list gets the plain empty-list state.
 *
 * @param {HTMLElement} container Element that holds the empty state.
 * @param {{ query: string }} context The active search term, empty when no
 *   search is active.
 */
function renderEmptyState(container, context) {
  const searchActive = context.query !== "";
  container.append(
    createEmptyState({
      variant: searchActive ? "no-search-results" : "no-tasks",
      query: context.query,
    })
  );
}

/**
 * Render a failed load: no rows and a visible plain-text message.
 *
 * @param {string} text Message to show in place of the task rows.
 */
function renderFailure(text) {
  elements.taskList.replaceChildren();
  elements.taskList.hidden = true;
  elements.listHead.hidden = true;
  elements.listMessage.replaceChildren();
  const message = document.createElement("p");
  message.className = "message message--error";
  message.textContent = text;
  elements.listMessage.append(message);
  elements.resultCount.textContent = "";
}

/**
 * Describe how many rows are shown out of the total the server reported.
 *
 * @param {number} shown Number of rows currently rendered.
 * @param {number} total Total number of matching tasks on the server.
 * @returns {string} Sentence for the result count line.
 */
function formatCount(shown, total) {
  const noun = total === 1 ? "task" : "tasks";
  return `Showing ${shown} of ${total} ${noun}`;
}

/**
 * Build one list item for a task record.
 *
 * Every value is inserted as text, never as markup.
 *
 * @param {object} task Task record from the API.
 * @returns {HTMLLIElement} Row showing title, description, dates and status.
 */
function createTaskRow(task) {
  const row = document.createElement("li");
  row.className = "task-row";

  const priority = createCell("task-row__priority", "Priority", task.priority);
  if (typeof task.priority === "string") {
    priority.dataset.priority = task.priority;
  }
  const status = createCell("task-row__status", "Status", task.status);
  if (typeof task.status === "string") {
    status.dataset.status = task.status;
  }

  row.append(
    createCell("task-row__title", "Title", task.title),
    createCell("task-row__description", "Description", task.description),
    createCell("task-row__created", "Created", task.created_at),
    createCell("task-row__due", "Due", task.due_date ?? "—"),
    priority,
    status
  );
  return row;
}

/**
 * Build one labelled cell of a task row.
 *
 * The column name is rendered visibly on narrow viewports from `data-label`,
 * and exposed to assistive technology at every width by a visually hidden
 * label span placed ahead of the value text.
 *
 * @param {string} className Class selecting the cell's column and style.
 * @param {string} label Column name for the cell.
 * @param {unknown} value Cell text; null or missing values render as "".
 * @returns {HTMLSpanElement} The cell element.
 */
function createCell(className, label, value) {
  const cell = document.createElement("span");
  cell.className = `task-row__cell ${className}`;
  cell.dataset.label = label;
  const column = document.createElement("span");
  column.className = "visually-hidden";
  column.textContent = `${label}: `;
  cell.append(column, document.createTextNode(String(value ?? "")));
  return cell;
}

/**
 * Mount the search bar and the sort dropdown and load the first page.
 */
function start() {
  elements.searchBar.append(
    createSearchBar({
      onChange: (value) => {
        state.q = value.trim();
        fetchTasks();
      },
    })
  );
  elements.sortDropdown.append(
    createSortDropdown({
      onChange: (sort, order) => {
        state.sort = sort;
        state.order = order;
        fetchTasks();
      },
    })
  );
  fetchTasks();
}

start();
