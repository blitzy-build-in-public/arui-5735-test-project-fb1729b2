// Sort dropdown for the task list view.

const SORT_OPTIONS = [
  { value: "created_at:asc", label: "Creation date — ascending" },
  { value: "created_at:desc", label: "Creation date — descending" },
  { value: "due_date:asc", label: "Due date — ascending" },
  { value: "due_date:desc", label: "Due date — descending" },
  { value: "priority:asc", label: "Priority — ascending" },
  { value: "priority:desc", label: "Priority — descending" },
  { value: "status:asc", label: "Status — ascending" },
  { value: "status:desc", label: "Status — descending" },
];

const DEFAULT_VALUE = "created_at:asc";

/**
 * Build the sort dropdown element.
 *
 * Each option value combines the sort field and the direction as
 * `field:order`; `onChange` receives the two parts separately, and the server
 * does the ordering.
 *
 * @param {{ onChange: (sort: string, order: string) => void }} options
 * @returns {HTMLSelectElement} The select element holding the eight options.
 */
export function createSortDropdown({ onChange }) {
  const select = document.createElement("select");
  select.id = "task-sort";
  select.className = "sort-dropdown";
  select.setAttribute("aria-label", "Sort tasks");

  for (const { value, label } of SORT_OPTIONS) {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = label;
    select.append(option);
  }
  select.value = DEFAULT_VALUE;

  select.addEventListener("change", () => {
    const [sort, order] = select.value.split(":");
    onChange(sort, order);
  });

  return select;
}
