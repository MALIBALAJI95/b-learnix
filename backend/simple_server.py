"""
Minimal backend starter - returns mock data without ML dependencies
This allows testing the API structure before installing ML libraries
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="B-Learnix AI - Simple Mode")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class QueryRequest(BaseModel):
    query: str
    subject: Optional[str] = None
    grade_level: Optional[str] = None

class Step(BaseModel):
    title: str
    description: str

class PromptTemplate(BaseModel):
    title: str
    description: str
    template: str

class ToolRecommendation(BaseModel):
    id: str
    name: str
    description: str
    category: str
    url: str
    is_free: bool
    steps: List[Step]
    prompt_templates: List[PromptTemplate]
    tags: List[str]

class QueryResponse(BaseModel):
    recommendations: List[ToolRecommendation]

# Mock data
MOCK_TOOLS = [
    {
        "id": "canva",
        "name": "Canva Education",
        "description": "Free design tool for creating worksheets, presentations, and infographics",
        "category": "Design",
        "url": "https://www.canva.com/education/",
        "is_free": True,
        "steps": [
            {"title": "Sign up", "description": "Create a free Canva Education account"},
            {"title": "Choose template", "description": "Browse education templates"},
            {"title": "Customize", "description": "Edit text, images, and colors"},
            {"title": "Download or share", "description": "Export as PDF or share link"}
        ],
        "prompt_templates": [
            {
                "title": "Math Worksheet",
                "description": "Template for creating math problems",
                "template": "Create a colorful math worksheet with 10 problems about [topic] for grade [X] students"
            }
        ],
        "tags": ["design", "worksheets", "presentations"]
    },
    {
        "id": "quizizz",
        "name": "Quizizz",
        "description": "Gamified quiz platform for interactive assessments",
        "category": "Assessment",
        "url": "https://quizizz.com",
        "is_free": True,
        "steps": [
            {"title": "Create account", "description": "Sign up as a teacher"},
            {"title": "Create quiz", "description": "Add questions with multiple choice"},
            {"title": "Assign to class", "description": "Share quiz code with students"},
            {"title": "Review results", "description": "Check student performance"}
        ],
        "prompt_templates": [
            {
                "title": "Science Quiz",
                "description": "Creating engaging science questions",
                "template": "Create 15 multiple choice questions about [topic] for grade [X] with fun explanations"
            }
        ],
        "tags": ["quiz", "assessment", "gamification"]
    }
]

@app.get("/")
def root():
    return {"message": "B-Learnix AI API - Simple Mode", "status": "running"}

@app.get("/api/v1/health")
def health():
    return {
        "status": "healthy",
        "mode": "simple",
        "message": "Running without ML dependencies"
    }

@app.post("/api/v1/query", response_model=QueryResponse)
def query(request: QueryRequest):
    """Return mock recommendations"""
    return QueryResponse(recommendations=MOCK_TOOLS)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
