# B-Learnix AI 🎓
   TO start the server 
   # Backend
cd "d:\Github\B-Learnix AI\b-learnix-ai\backend"
python production_server.py

# Frontend (in another terminal)
cd "d:\Github\B-Learnix AI\b-learnix-ai\frontend"
npm run dev


 
**Find the Perfect AI Tools for Your Classroom**

B-Learnix AI is a free, open-source platform that helps teachers discover and use AI tools to create engaging learning experiences. Teachers simply describe what they want to create, and the platform recommends relevant AI tools with step-by-step instructions and ready-to-use prompt templates.

## ✨ Key Features

- 🎯 **Personalized Recommendations** - Get AI tool suggestions based on grade level and subject
- 📚 **Step-by-Step Guides** - Detailed instructions for using each tool in your classroom
- ✨ **Ready-to-Use Prompts** - Copy and paste prompt templates designed for educators
- 🔓 **100% Free & Open Source** - No subscriptions, no hidden costs, no data tracking
- 🤖 **Open-Source LLM** - Uses Mistral 7B for all recommendations (no OpenAI)
- 🔍 **Semantic Search** - Intelligent tool discovery using vector embeddings

## 🏗️ Architecture

B-Learnix AI uses a modern RAG (Retrieval-Augmented Generation) pipeline:

```
Teacher Query → Embedding → Vector Search → LLM Context → Structured Response
```

### Tech Stack

**Backend:**
- FastAPI 0.109.0 - High-performance web framework
- Qdrant 1.7.0 - Vector database for semantic search
- Mistral 7B - Open-source LLM for recommendations
- Sentence Transformers - Semantic embeddings (all-MiniLM-L6-v2)

**Frontend:**
- React 18.2.0 - Component-based UI
- Vite 5.0.8 - Fast build tool
- React Router 6 - Client-side routing
- Zustand 4.4.7 - Lightweight state management
- Lucide React - Icon library

**Infrastructure:**
- Docker & Docker Compose - Containerization and orchestration
- Pytest - Python testing framework

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose (recommended for easiest setup)
- Python 3.10+ (for local development)
- Node.js 18+ (for local frontend development)
- 4GB RAM minimum (8GB+ recommended for LLM)
- 10GB disk space for models

### With Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/B-Learnix-AI.git
cd B-Learnix-AI

# Start all services
docker-compose up -d

# Initialize the knowledge base
docker exec learnix-backend python /app/scripts/index_tools.py
```

Access the application at `http://localhost`

### Local Development Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your configuration

# Start Qdrant (in separate terminal or Docker)
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant:v1.7.0

# Run backend
uvicorn app.main:app --reload --port 8000

# In another terminal, initialize knowledge base
python scripts/index_tools.py
```

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start dev server
npm run dev
```

Access frontend at `http://localhost:5173`

## 📖 Usage

### 1. Search for AI Tools

Visit the homepage and describe what you want to create:
- Example: "Create an interactive math quiz for middle school"
- Example: "Make creative writing assignments more engaging"
- Example: "Design visual presentations for history class"

### 2. View Recommendations

The platform returns relevant AI tools with:
- Tool description and direct link
- Free/paid status
- **Step-by-Step Guide** - How to use the tool
- **Prompt Templates** - Copy-paste ready prompts for your use case
- Tags and categories for easy filtering

### 3. Implement in Your Class

- Follow the step-by-step guide for your chosen tool
- Copy prompt templates and customize for your students
- Track which tools work best for your classroom

## 🗂️ Project Structure

```
B-Learnix-AI/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── v1/
│   │   │   │   ├── health.py      # Health check endpoints
│   │   │   │   ├── query.py       # Main query endpoint
│   │   │   │   └── documents.py   # Document management
│   │   │   └── deps.py            # Dependency injection
│   │   ├── core/
│   │   │   ├── config.py          # Application settings
│   │   │   └── security.py        # Security utilities
│   │   ├── models/
│   │   │   └── schemas.py         # Pydantic models
│   │   ├── services/
│   │   │   ├── embedding_service.py    # Sentence Transformers
│   │   │   ├── llm_service.py          # Mistral LLM
│   │   │   ├── vector_store_service.py # Qdrant operations
│   │   │   └── rag_service.py          # RAG orchestration
│   │   ├── utils/
│   │   │   ├── logger.py          # Logging setup
│   │   │   └── vector_store.py    # Vector store utilities
│   │   └── main.py                # FastAPI app
│   ├── scripts/
│   │   └── index_tools.py         # Knowledge base indexing
│   ├── tests/
│   │   ├── test_health.py         # Health check tests
│   │   └── test_query.py          # Query endpoint tests
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   ├── Dockerfile
│   └── pytest.ini
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Header.jsx         # App header
│   │   │   ├── SearchBar.jsx      # Search form
│   │   │   ├── ToolCard.jsx       # Tool recommendation card
│   │   │   ├── ToolRecommendations.jsx  # Tool grid
│   │   │   └── LoadingSpinner.jsx # Loading state
│   │   ├── pages/
│   │   │   ├── HomePage.jsx       # Landing page
│   │   │   └── ResultsPage.jsx    # Results display
│   │   ├── services/
│   │   │   └── queryService.js    # API client
│   │   ├── store/
│   │   │   └── useStore.js        # Zustand store
│   │   ├── App.jsx                # Main app
│   │   ├── main.jsx               # React entry point
│   │   └── index.css              # Global styles
│   ├── public/
│   │   └── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
└── README.md
```

## 🔧 Configuration

### Backend Configuration (.env)

```env
# Qdrant Vector Database
QDRANT_HOST=localhost
QDRANT_PORT=6333
QDRANT_API_KEY=changeMe123

# LLM Model Configuration
LLM_MODEL=mistralai/Mistral-7B-Instruct-v0.2
LLM_DEVICE=cpu              # 'cpu' or 'cuda'
LLM_TEMPERATURE=0.7
LLM_MAX_TOKENS=1024

# Embedding Configuration
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# RAG Configuration
TOP_K_RETRIEVAL=5
SIMILARITY_THRESHOLD=0.7

# Security
SECRET_KEY=your-secret-key
ALLOWED_ORIGINS=http://localhost:5173

# Debug
DEBUG=false
LOG_LEVEL=INFO
```

### Frontend Configuration (.env)

```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=B-Learnix AI
```

## 📚 Knowledge Base

The platform includes 5 curated AI tools perfect for educators:

1. **Canva Education** - Design worksheets, presentations, infographics
2. **Quizizz** - Create gamified quizzes and assessments
3. **HuggingFace Spaces** - Access open-source LLMs and ML models
4. **Craiyon** - Generate images for visual learning
5. **Google Slides** - Create collaborative presentations

Each tool includes step-by-step instructions, prompt templates, and grade-level recommendations.

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

### Run specific test

```bash
pytest tests/test_health.py -v
pytest tests/test_query.py -v
```

## 📊 API Endpoints

### Health Checks

```
GET /api/v1/health       # Comprehensive health status
GET /api/v1/ready        # Kubernetes readiness probe
GET /api/v1/live         # Kubernetes liveness probe
```

### Main Query Endpoint

```
POST /api/v1/query
Content-Type: application/json

{
  "query": "Create interactive math quizzes",
  "subject": "Math",
  "grade_level": "Middle"
}

Response:
{
  "recommendations": [
    {
      "id": "quizizz",
      "name": "Quizizz",
      "description": "...",
      "category": "Assessment",
      "url": "https://quizizz.com",
      "is_free": true,
      "steps": [...],
      "prompt_templates": [...],
      "tags": [...]
    }
  ]
}
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines

- Follow PEP 8 for Python code
- Use ESLint/Prettier for JavaScript
- Write tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙋 Support & Feedback

- **Issues:** Report bugs on GitHub Issues
- **Discussions:** Join project discussions on GitHub Discussions
- **Email:** support@b-learnix.edu

## 🚀 Roadmap

- [ ] Integration with more AI tools
- [ ] Teacher community ratings and reviews
- [ ] Personalized learning path recommendations
- [ ] Integration with Google Classroom
- [ ] Multi-language support
- [ ] Mobile app
- [ ] Advanced analytics dashboard

## 🙏 Acknowledgments

- Mistral AI - Open-source LLM
- Qdrant - Vector database
- HuggingFace - ML community and models
- All educators using AI to enhance learning

## 🌟 Show Your Support

If B-Learnix AI helps your classroom, please consider:
- ⭐ Starring the repository
- 🔀 Sharing with fellow educators
- 🐛 Reporting bugs or suggesting features
- 📝 Contributing improvements

---

**Made with ❤️ for educators. Build amazing learning experiences with AI.**