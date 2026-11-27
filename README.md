# B-Learnix AI

**Curated AI Teaching Tools and Classroom Master Prompts for Educators**

[![Live App](https://img.shields.io/badge/Live%20App-Vercel-000000?logo=vercel)](https://b-learnix.vercel.app/)
[![Frontend CI](https://github.com/MALIBALAJI95/b-learnix/actions/workflows/ci.yml/badge.svg)](https://github.com/MALIBALAJI95/b-learnix/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Live Deployment:** [https://b-learnix.vercel.app/](https://b-learnix.vercel.app/)

## Overview

**B-Learnix AI** is an open-source React web application designed to help K–12 and higher-education teachers discover vetted AI teaching tools, follow practical step-by-step setup guides, and copy classroom-ready master prompts with customizable placeholders (`{grade_level}`, `{subject}`, `{topic}`, and more). Built as a zero-login, client-side static web app and deployed on Vercel, it gives educators instant access to curated workflows across lesson planning, student tutoring, reading adaptation, interactive classroom engagement, feedback, quizzes, and presentations.

---

## Problem Statement

Educators increasingly want to use AI to reduce lesson-planning overhead, differentiate reading levels, and design formative checks, yet many struggle with:

- **Tool overload:** Hundreds of generic AI products exist, making it difficult to identify classroom-appropriate options and check whether a free plan is available.
- **Blank-page prompt friction:** Even after picking a tool, teachers spend extra time figuring out how to structure prompts for specific grade levels, subjects, and learning objectives.
- **Fragmented documentation:** Links to official tool homepages and help centers are scattered across bookmarks and blog posts.

## Project Vision

B-Learnix AI aims to provide a fast, zero-login, community-maintained reference hub where teachers can move from *need* to *classroom-ready material* in seconds—starting with a clean static catalog today and evolving into a well-tested, filterable, contributor-friendly open-source educator toolkit.

## Key Features

- **14 Curated AI Teaching Tools:** Covers lesson planning, student tutoring, general AI, document-grounded notes, differentiated worksheets, interactive lessons, instruction planning, feedback & assessment, quiz generation, presentations, writing support, and reading practice.
- **Instant Client-Side Search:** Filter tools in real time by tool name, description, or category label with live result counts and a quick search reset.
- **Step-by-Step How-To Guides:** Hover or focus/click any tool title to view numbered getting-started steps.
- **Copy-Ready Master Prompts:** Open any tool's master prompt drawer with `{grade_level}`, `{subject}`, `{topic}`, and related placeholders, and copy it to the clipboard in one click (with automatic fallback and error feedback).
- **Direct Official & Docs Links:** Every tool card links directly to the tool's official website and documentation (`rel="noopener noreferrer"`).
- **Zero Backend Required:** Runs completely in the browser as a lightweight static SPA with an error boundary and fallback 404 route.

For full implementation details, see [docs/FEATURES.md](docs/FEATURES.md).

## How It Works

1. Open B-Learnix AI at [https://b-learnix.vercel.app/](https://b-learnix.vercel.app/) (or `http://localhost:5173` in local development).
2. Browse the 14 tool cards or type a keyword (such as `lesson planning`, `quiz`, or `assessment`) into the search bar.
3. Hover or focus/activate a tool name to read its step-by-step **How to Use** guide.
4. Click the external link icon to open the tool's website or the book icon to view its official documentation.
5. Click **Show Master Prompt**, then click **Copy Prompt** to copy the template and customize placeholders like `{grade_level}` and `{topic}` inside the tool.

## Verified Technology Stack

Verified directly against [`frontend/package.json`](frontend/package.json):

| Layer            | Technology               | Version (`package.json`) |
| ---------------- | ------------------------ | ------------------------ |
| UI Framework     | React                    | `^18.2.0`                |
| Routing          | React Router DOM         | `^6.21.2`                |
| State Management | Zustand                  | `^4.4.7`                 |
| Icons            | Lucide React             | `^0.307.0`               |
| Build Tool       | Vite + `@vitejs/plugin-react` | `^5.0.8` / `^4.2.1` |
| Minifier         | Terser                   | `^5.46.0`                |
| Linting & Format | ESLint & Prettier        | `^8.55.0` / `^3.1.1`     |

## Screenshots

No screenshots are currently committed to this repository.

> Contributors adding UI changes are encouraged to include before/after screenshots in pull requests (see [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md)) or add preview assets under `docs/screenshots/`.

## Local Installation Instructions

### Prerequisites

- **Node.js** 18 or higher (verified on Node.js 22)
- **npm** (bundled with Node.js)

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/MALIBALAJI95/b-learnix.git
cd b-learnix

# 2. Install frontend dependencies
cd frontend
npm install

# 3. Start the development server
npm run dev
```

Visit `http://localhost:5173` in your browser.

## Environment Configuration

An example environment file is provided at [`frontend/.env.example`](frontend/.env.example):

```env
# Optional application display name
VITE_APP_NAME=B-Learnix AI

# Optional backend API base URL (unused in standalone client-side catalog mode)
VITE_API_URL=http://localhost:8000/api/v1
```

Because B-Learnix AI runs entirely client-side right now, copying `.env.example` to `.env` is optional.

## Development Commands

Run all commands from the `frontend/` directory:

```bash
npm run dev           # Start Vite development server (port 5173)
npm start             # Alias for Vite development server
npm run build         # Build production static bundle to frontend/dist/
npm run preview       # Preview the production build locally
npm run lint          # Lint src/ with ESLint
npm run format        # Format src/ JS, JSX, and CSS with Prettier
npm run format:check  # Check formatting without writing files
```

See [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md) for architecture and tooling notes.

## Project Directory Structure

```text
b-learnix/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml
│   │   ├── config.yml
│   │   └── feature_request.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── ci.yml
├── docs/
│   ├── DEVELOPMENT.md
│   └── FEATURES.md
├── frontend/
│   ├── public/
│   │   └── favicon.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── ErrorBoundary.css
│   │   │   ├── ErrorBoundary.jsx
│   │   │   ├── Header.css
│   │   │   ├── Header.jsx
│   │   │   ├── LoadingSpinner.css
│   │   │   ├── LoadingSpinner.jsx
│   │   │   ├── SearchBar.css
│   │   │   ├── SearchBar.jsx
│   │   │   ├── ToolCard.css
│   │   │   ├── ToolCard.jsx
│   │   │   ├── ToolRecommendations.css
│   │   │   └── ToolRecommendations.jsx
│   │   ├── data/
│   │   │   └── toolsCatalog.js
│   │   ├── pages/
│   │   │   ├── ToolsCatalog.css
│   │   │   └── ToolsCatalog.jsx
│   │   ├── store/
│   │   │   └── useStore.js
│   │   ├── utils/
│   │   │   └── clipboard.js
│   │   ├── App.css
│   │   ├── App.jsx
│   │   ├── index.css
│   │   └── main.jsx
│   ├── .env.example
│   ├── .eslintrc.cjs
│   ├── .prettierignore
│   ├── .prettierrc
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.js
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

## Contributing

Contributions are welcome! Please read:

- [CONTRIBUTING.md](CONTRIBUTING.md) — Developer workflow, how to add new AI tools, and **Good First Issues**
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — Community expectations and reporting guidelines
- [SECURITY.md](SECURITY.md) — How to report security vulnerabilities responsibly

## Roadmap

### Near-Term (Frontend Polish & Quality)

- Add automated unit and component tests (e.g., Vitest + React Testing Library) for search filtering, catalog data integrity, and store behavior.
- Add category filter pills and a free-only filter toggle alongside keyword search.
- Connect the light/dark theme toggle in `Header.jsx` to `useStore` and align `ToolsCatalog.css` with theme variables in `index.css`.

### Mid-Term (Educator Workflow)

- Interactive prompt variable inputs (fill `{grade_level}`, `{subject}`, and `{topic}` before copying).
- Automated CI link validation for external tool and documentation URLs.
- Community-contributed subject-specific prompt collections.

## License and Acknowledgements

- **License:** Distributed under the [MIT License](LICENSE).
- **Author:** Maintained by [Balaji Mali](https://github.com/MALIBALAJI95).
- **Acknowledgements:** Built with React, Vite, Zustand, React Router, and Lucide Icons, and inspired by educators integrating AI thoughtfully into the classroom.
