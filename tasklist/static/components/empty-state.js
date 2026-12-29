// Empty state illustrations for the task list view.

const SVG_NS = "http://www.w3.org/2000/svg";

const VARIANTS = {
  "no-tasks": {
    label: "Empty clipboard with a plus sign",
    artwork: noTasksArtwork,
    message: () => "No tasks yet",
  },
  "no-search-results": {
    label: "Magnifying glass over a document with no matches",
    artwork: noSearchResultsArtwork,
    message: (query) => `No tasks match "${query}"`,
  },
};

/**
 * Build the empty state shown when the task list has no rows.
 *
 * The variant chooses both the illustration and the wording: `no-tasks` for a
 * list that holds nothing, `no-search-results` for a search that matched
 * nothing. Every string, the query included, is inserted as text.
 *
 * @param {{ variant: string, query?: string }} options Which empty state to
 *   draw and, for `no-search-results`, the search term that matched nothing.
 * @returns {HTMLDivElement} Element holding the illustration and its message.
 */
export function createEmptyState({ variant, query = "" }) {
  if (!Object.hasOwn(VARIANTS, variant)) {
    throw new RangeError(`Unknown empty state variant: ${String(variant)}`);
  }
  const spec = VARIANTS[variant];

  const container = document.createElement("div");
  container.className = "empty-state";
  container.dataset.variant = variant;

  const illustration = createSvgElement("svg", {
    class: "empty-state__illustration",
    viewBox: "0 0 160 120",
    role: "img",
    "aria-label": spec.label,
    focusable: "false",
  });
  illustration.append(spec.artwork());

  const message = document.createElement("p");
  message.className = "empty-state__message";
  message.textContent = spec.message(query);

  container.append(illustration, message);
  return container;
}

/**
 * Build the artwork for an empty task list: a clipboard awaiting its first row.
 *
 * @returns {SVGGElement} Decorative shapes, hidden from assistive technology.
 */
function noTasksArtwork() {
  const artwork = createSvgElement("g", { "aria-hidden": "true" });
  artwork.append(
    createSvgElement("rect", {
      class: "empty-state__board",
      x: "42",
      y: "24",
      width: "76",
      height: "82",
      rx: "8",
    }),
    createSvgElement("rect", {
      class: "empty-state__board",
      x: "64",
      y: "14",
      width: "32",
      height: "18",
      rx: "6",
    }),
    createSvgElement("circle", {
      class: "empty-state__dashes",
      cx: "80",
      cy: "66",
      r: "20",
    }),
    createSvgElement("path", {
      class: "empty-state__accent",
      d: "M80 56v20M70 66h20",
    }),
    createSvgElement("path", {
      class: "empty-state__dashes",
      d: "M58 94h44",
    })
  );
  return artwork;
}

/**
 * Build the artwork for a search with no matches: a magnifier over a document.
 *
 * @returns {SVGGElement} Decorative shapes, hidden from assistive technology.
 */
function noSearchResultsArtwork() {
  const artwork = createSvgElement("g", { "aria-hidden": "true" });
  artwork.append(
    createSvgElement("rect", {
      class: "empty-state__board",
      x: "32",
      y: "18",
      width: "66",
      height: "84",
      rx: "6",
    }),
    createSvgElement("path", {
      class: "empty-state__detail",
      d: "M44 36h42M44 48h34M44 60h38",
    }),
    createSvgElement("circle", {
      class: "empty-state__lens",
      cx: "102",
      cy: "74",
      r: "22",
    }),
    createSvgElement("path", {
      class: "empty-state__handle",
      d: "M118 90l16 16",
    }),
    createSvgElement("path", {
      class: "empty-state__detail",
      d: "M95 67l14 14M109 67l-14 14",
    })
  );
  return artwork;
}

/**
 * Create an SVG element with the given attributes.
 *
 * @param {string} name Local element name, without a namespace prefix.
 * @param {Record<string, string>} attributes Attribute names and values.
 * @returns {SVGElement} The element carrying those attributes.
 */
function createSvgElement(name, attributes) {
  const element = document.createElementNS(SVG_NS, name);
  for (const [attribute, value] of Object.entries(attributes)) {
    element.setAttribute(attribute, value);
  }
  return element;
}
