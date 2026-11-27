# Contributing to B-Learnix AI

Thank you for your interest in contributing to **B-Learnix AI**! Whether you are an educator suggesting a useful AI tool, improving prompt templates, fixing a bug, or enhancing accessibility, your contributions help teachers save time in the classroom.

Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before participating.

## Ways to Contribute

- **Add or update AI teaching tools** in `frontend/src/data/toolsCatalog.js`
- **Improve master prompts or step-by-step guides** for classroom readiness
- **Report bugs or broken tool links** using the Bug Report issue template
- **Propose new features** using the Feature Request issue template
- **Improve accessibility, responsiveness, tests, and documentation**

## Developer Setup

### Prerequisites

- Node.js 18+ (tested with Node 22) and npm

### Local Workflow

1. Fork the repository and clone your fork:

   ```bash
   git clone https://github.com/<your-username>/b-learnix.git
   cd b-learnix/frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Start the development server:

   ```bash
   npm run dev
   ```

   The app will be served at `http://localhost:5173`.

4. Validate your changes before opening a pull request:

   ```bash
   npm run lint
   npm run format:check
   npm run build
   ```

## Adding or Updating AI Teaching Tools

All catalog entries live in `frontend/src/data/toolsCatalog.js`. Each entry must include every field below:

```js
{
  tool_id: 'unique_snake_case_id',
  name: 'Tool Name',
  description: 'Clear one-sentence summary of what the tool helps educators do.',
  category: 'lesson_planning', // Must match a key in CATEGORY_LABELS
  url: 'https://official-tool-url.example/',
  documentation_url: 'https://official-docs-url.example/',
  is_free: true, // true if a free plan or free educator tier exists
  how_to_use: '1. Step one\n2. Step two\n3. Step three',
  master_prompt: 'Classroom-ready prompt with {grade_level} and {topic} placeholders.'
}
```

### Tool Submission Checklist

- Verify both `url` and `documentation_url` load cleanly over HTTPS.
- Confirm `is_free` accurately reflects current pricing/educator tier availability.
- Use an existing key from `CATEGORY_LABELS`, or add a new category key along with a matching `.category-badge.<category>` style in `frontend/src/pages/ToolsCatalog.css`.
- Keep `master_prompt` actionable and adaptable with clear `{placeholder}` variables.

## Pull Request Workflow

1. Create a feature branch from `main` (e.g., `git checkout -b feat/add-tool-xyz`).
2. Keep changes focused and well-scoped.
3. Run `npm run lint` and `npm run build` inside `frontend/`.
4. Open a pull request against `main` and fill out the PR template checklist.

## Good First Issues

Looking for a place to start? These areas reflect real gaps in the current repository:

1. **Add automated unit and component tests** (e.g., Vitest + React Testing Library) for `ToolsCatalog`, `useStore`, and search filtering.
2. **Add category and free/paid filter controls** in `ToolsCatalog.jsx` so educators can filter directly by category or free-only tools.
3. **Wire up the light/dark theme toggle** in `Header.jsx` and unify `ToolsCatalog.css` colors with CSS custom properties in `index.css` so both `[data-theme="light"]` and `[data-theme="dark"]` render consistently.
4. **Add copyable/fillable prompt placeholders** so teachers can fill `{grade_level}` and `{topic}` inline before copying the prompt.
5. **Clean up unused legacy files** (`frontend/tsconfig.json` and unused search/recommendation components, or integrate them into a dedicated route after review).
6. **Add an automated link-checker script** to verify external tool and documentation URLs periodically.
