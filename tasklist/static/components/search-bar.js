// Search bar for the task list view.

const DEBOUNCE_MS = 300;

/**
 * Build the search bar element.
 *
 * `onChange` is called with the input value once typing pauses for 300 ms, so
 * a burst of keystrokes produces a single search request.
 *
 * @param {{ onChange: (query: string) => void }} options
 * @returns {HTMLElement} Container holding the search input.
 */
export function createSearchBar({ onChange }) {
  const container = document.createElement("div");
  container.className = "search-bar";

  const input = document.createElement("input");
  input.id = "task-search";
  input.type = "search";
  input.className = "search-bar__input";
  input.placeholder = "Search tasks by title or description";
  input.setAttribute("aria-label", "Search tasks");

  let timer = null;

  input.addEventListener("input", () => {
    if (timer !== null) {
      clearTimeout(timer);
    }
    timer = setTimeout(() => {
      timer = null;
      onChange(input.value);
    }, DEBOUNCE_MS);
  });

  container.append(input);
  return container;
}
