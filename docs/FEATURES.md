# Feature Documentation

This document describes the features currently implemented and verified in the B-Learnix AI source code (`frontend/src/`).

## 1. Curated AI Teaching Tools Catalog

- **Source:** [`frontend/src/data/toolsCatalog.js`](../frontend/src/data/toolsCatalog.js), rendered by [`frontend/src/pages/ToolsCatalog.jsx`](../frontend/src/pages/ToolsCatalog.jsx)
- **Catalog size:** 14 curated AI teaching tools across 12 categories (`CATEGORY_LABELS`):
  - Lesson Planning (`MagicSchool AI`)
  - Student Tutoring (`Khan Academy (Khanmigo)`)
  - General AI (`ChatGPT`)
  - Document AI (`NotebookLM`)
  - Worksheets (`Diffit`)
  - Interactive Learning (`Curipod`)
  - Instruction Planning (`Eduaide AI`)
  - Feedback & Assessment (`Brisk Teaching`, `Formative`)
  - Quiz Generation (`Quizizz`)
  - Presentations (`Canva for Education`, `SlidesAI`)
  - Writing (`Grammarly`)
  - Reading (`ReadTheory`)
- **Tool metadata:** Each card displays the tool name, description, category badge, `Free` badge (when `is_free` is `true`), official website link, and official documentation link (opening safely in a new tab with `rel="noopener noreferrer"`).

## 2. Real-Time Client-Side Search

- **Implementation:** `filteredTools` memoized filter in `ToolsCatalog.jsx`
- **Behavior:**
  - Filters the 14 tools instantaneously as you type, matching against `tool.name`, `tool.description`, and the human-readable category label.
  - Displays a live match count (`Showing X of 14 tools`) via an `aria-live="polite"` status indicator.
  - Includes a clear-search button inside the input and a **Clear Search** action in the empty-results state.

## 3. Step-by-Step How-To Guides

- **Implementation:** `tool-tooltip` in `ToolsCatalog.jsx`
- **Behavior:**
  - Hovering over, focusing, or activating a tool's title button reveals its numbered `how_to_use` workflow steps.
  - Dismissible via mouse leave, blur, toggle click, or the `Escape` key.

## 4. Master Prompt Drawer & Clipboard Copy

- **Implementation:** `prompt-section` in `ToolsCatalog.jsx` and [`frontend/src/utils/clipboard.js`](../frontend/src/utils/clipboard.js)
- **Behavior:**
  - Clicking **Show Master Prompt** opens a bottom overlay drawer displaying the tool's ready-to-use classroom prompt template with `{placeholder}` variables (such as `{grade_level}`, `{subject}`, and `{topic}`).
  - Clicking **Copy Prompt** copies the prompt via the Clipboard API (with a `document.execCommand('copy')` fallback), shows visual confirmation (`Copied!`), and automatically closes the drawer after 1.5 seconds if the same tool remains open.
  - Can also be closed manually using **Hide Master Prompt**, the close (`X`) button, or pressing `Escape`.

## 5. Error Handling & Fallback Routing

- **Error Boundary:** [`frontend/src/components/ErrorBoundary.jsx`](../frontend/src/components/ErrorBoundary.jsx) catches unexpected React rendering errors and offers a **Reload Page** action.
- **404 Fallback Route:** Unknown client-side routes render a `NotFoundPage` with a link back to `/`.
- **Theme State Store:** [`frontend/src/store/useStore.js`](../frontend/src/store/useStore.js) manages `theme` (`light` / `dark`) via Zustand and sets `data-theme` on `document.documentElement` in `App.jsx`. *(Note: The catalog currently uses a dark visual palette in `ToolsCatalog.css`; wiring a visible theme toggle and light-mode tokens to `ToolsCatalog.css` is tracked in `CONTRIBUTING.md` and the project roadmap.)*

## 6. Reusable / Legacy Components

The repository also retains earlier UI components in `frontend/src/components/` (`SearchBar.jsx`, `ToolCard.jsx`, `ToolRecommendations.jsx`, `LoadingSpinner.jsx`) that are not currently mounted in `App.jsx` or `ToolsCatalog.jsx`. They are preserved for future search/recommendation enhancements.
