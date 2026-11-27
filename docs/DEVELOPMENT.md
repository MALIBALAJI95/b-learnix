# Developer Setup & Architecture Guide

## Prerequisites

- **Node.js:** 18+ (validated on Node.js 22 with npm 10)
- **Git**

## Local Setup

```bash
git clone https://github.com/MALIBALAJI95/b-learnix.git
cd b-learnix/frontend
npm install
```

Optional environment setup:

```bash
cp .env.example .env
```

Start the Vite development server:

```bash
npm run dev
```

Open `http://localhost:5173` in your browser.

## Available Scripts (`frontend/package.json`)

| Command                | Purpose                                              |
| ---------------------- | ---------------------------------------------------- |
| `npm run dev`          | Start Vite dev server on `0.0.0.0:5173`              |
| `npm start`            | Alias for `vite --host 0.0.0.0 --port 5173`          |
| `npm run build`        | Build production static bundle into `frontend/dist/` |
| `npm run preview`      | Preview the built production bundle locally          |
| `npm run lint`         | Run ESLint across `src/` (`.js` and `.jsx` files)    |
| `npm run format`       | Format source and CSS files with Prettier            |
| `npm run format:check` | Check formatting without modifying files             |

## Architecture Overview

B-Learnix AI is a client-side single-page React application built with Vite:

- **Entry & Routing:** `frontend/src/main.jsx` mounts `frontend/src/App.jsx`, which wraps `BrowserRouter` in `ErrorBoundary` and renders `Header` + `ToolsCatalog` at `/`, with a `NotFoundPage` fallback for `*`.
- **Catalog Data:** `frontend/src/data/toolsCatalog.js` exports `TOOLS_CATALOG` (14 curated tools) and `CATEGORY_LABELS` (12 category display names).
- **State Store:** `frontend/src/store/useStore.js` provides a Zustand store (`useStore`) with safe `localStorage` access for theme state and reusable search state fields.
- **Utilities:** `frontend/src/utils/clipboard.js` provides `copyToClipboard()` with Clipboard API + `execCommand` fallback.
- **Build & Minification:** `frontend/vite.config.js` outputs minified static assets to `frontend/dist/` using `terser`. It also retains a `/api` dev proxy to `http://localhost:8000` for optional future backend integration, though no backend is currently required or included.

## Code Style & Validation

- ESLint configuration: `frontend/.eslintrc.cjs`
- Prettier configuration: `frontend/.prettierrc` and `frontend/.prettierignore`
- Automated CI: `.github/workflows/ci.yml` runs `npm ci`, `npm run lint`, and `npm run build` on pushes and pull requests to `main`.
