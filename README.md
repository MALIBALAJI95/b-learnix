# B-Learnix AI 🎓

**Curated AI Teaching Tools for Educators**

B-Learnix AI is a free, open-source web application that helps teachers discover and use AI tools effectively in the classroom. Browse a curated catalog of 13+ AI teaching tools with step-by-step guides, master prompts, and classroom-ready templates.

## ✨ Key Features

- 📚 **13+ Curated AI Tools** - MagicSchool AI, Khan Academy, ChatGPT, NotebookLM, Diffit, Curipod, and more
- 📖 **Step-by-Step Guides** - Detailed instructions for using each tool
- 📝 **Master Prompts** - Copy-paste prompts designed specifically for classroom use
- 🎨 **Light & Dark Theme** - Comfortable viewing in any lighting condition
- 🔓 **100% Free & Open Source** - No subscriptions, no login, no tracking
- ⚡ **Fast & Lightweight** - Instant access, no backend required

## Getting Started

### Prerequisites
- Node.js 18+ (download from [nodejs.org](https://nodejs.org))
- npm (included with Node.js)

### Installation & Run

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev

# Open in browser: http://localhost:5173
```

### Production Build

```bash
cd frontend

# Create optimized production build
npm run build

# Preview production build
npm run preview
```

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Header.jsx              - Navigation and theme toggle
│   │   ├── SearchBar.jsx           - Search interface
│   │   ├── ToolCard.jsx            - Individual tool display card
│   │   ├── ToolRecommendations.jsx - Tool grid display
│   │   ├── LoadingSpinner.jsx      - Loading state indicator
│   │   ├── ToolCard.css
│   │   ├── Header.css
│   │   ├── SearchBar.css
│   │   ├── LoadingSpinner.css
│   │   ├── ToolRecommendations.css
│   ├── pages/
│   │   ├── ToolsCatalog.jsx        - Main tools catalog page
│   │   └── ToolsCatalog.css
│   ├── store/
│   │   └── useStore.js             - Zustand state management
│   ├── App.jsx                     - Main app component
│   ├── main.jsx                    - React entry point
│   ├── App.css                     - Global styles
│   └── index.css                   - Base styles
├── package.json
├── vite.config.js
├── tsconfig.json
└── index.html
```

## Included AI Teaching Tools

The platform includes detailed information for 13+ AI teaching tools:

1. **MagicSchool AI** - Lesson plans, worksheets, rubrics, differentiation
2. **Khan Academy (Khanmigo)** - AI tutoring and personalized learning
3. **ChatGPT** - Content creation, brainstorming, explanations
4. **NotebookLM** - Document-based learning and summarization
5. **Diffit** - Differentiated worksheets at different reading levels
6. **Curipod** - Interactive lessons with live polls and discussions
7. **Eduaide AI** - Teaching assistance and differentiated instruction
8. **Brisk Teaching** - Real-time feedback via Google Docs integration
9. **Quizizz** - Gamified quizzes and formative assessments
10. **Formative** - Real-time assessment and student feedback
11. **Canva for Education** - Design tool for presentations and worksheets
12. **SlidesAI** - Auto-generate presentations from text
13. **Grammarly** - Writing improvement and grammar checking

Each tool includes:
✓ Direct link to the tool
✓ Description of what it does
✓ Free/Paid status
✓ Step-by-step how-to guide
✓ Master prompts ready to copy-paste

## How It Works

1. **Open the App** - Visit http://localhost:5173 (development) or deploy to a server
2. **Browse Tools** - Explore the complete catalog of 13+ AI teaching tools
3. **View Tool Details** - Click on a tool to see its description, link, and how-to guide
4. **Read the Guide** - Follow step-by-step instructions for using the tool
5. **Copy Master Prompt** - Use the ready-made prompt for your specific teaching need
6. **Toggle Theme** - Switch between light and dark modes for comfortable viewing

## Adding More Tools

To add new AI tools to the catalog, edit [frontend/src/pages/ToolsCatalog.jsx](frontend/src/pages/ToolsCatalog.jsx) and add entries to the `tools` array:

```javascript
{
  tool_id: "unique_id",
  name: "Tool Name",
  description: "What this tool does",
  category: "lesson_planning", // or other category
  url: "https://tool-website.com",
  documentation_url: "https://help.tool.com",
  is_free: true, // or false
  how_to_use: "1. Step one\n2. Step two\n3. Step three...",
  master_prompt: "Prompt template with {placeholders} for teachers"
}
```

## Technology Stack

- **React 18.2.0** - User interface framework
- **Vite 5.0.8** - Fast build tool and dev server
- **Zustand 4.4.7** - Lightweight state management
- **Axios 1.6.2** - HTTP client
- **Lucide React 0.307** - Beautiful icon library
- **React Router 6.21.2** - Client-side routing

## Deployment

The built app is a static site with no backend dependencies. Build the project and deploy to any static hosting:

```bash
cd frontend
npm run build
# Upload 'dist' folder to your hosting service
```

### Deploy to Popular Platforms

- **GitHub Pages** - Free, simple deployment
- **Netlify** - Drag & drop, automatic builds
- **Vercel** - Optimized for React apps
- **AWS S3 + CloudFront** - Scalable solution
- **Heroku** - Self-contained deployment

## License

MIT License - Free to use, modify, and distribute

## Support & Contributing

- **Report Issues** - Open an issue on GitHub
- **Suggest Tools** - Submit new tools to include
- **Improve UI** - Help enhance the interface
- **Fix Bugs** - Contribute improvements

## 🎓 Made for Educators

B-Learnix AI is built to help teachers integrate AI into their classrooms. If this tool helps you, please consider starring the repository and sharing it with fellow educators!

---

**B-Learnix AI: Making AI tools accessible to every educator.** 🚀