"""
Production backend with JSON-based AI tools database
This version provides full API functionality without requiring ML dependencies
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import json
from pathlib import Path
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="B-Learnix AI",
    description="AI Tool Recommendation Platform for Educators",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load tools database
TOOLS_DB_PATH = Path(__file__).parent / "data" / "ai_tools.json"
TOOLS_DB = []

def load_tools_database():
    """Load AI tools from JSON file"""
    global TOOLS_DB
    try:
        with open(TOOLS_DB_PATH, 'r', encoding='utf-8') as f:
            TOOLS_DB = json.load(f)
        logger.info(f"✅ Loaded {len(TOOLS_DB)} AI tools from database")
    except Exception as e:
        logger.error(f"❌ Error loading tools database: {e}")
        TOOLS_DB = []

# Load data on startup
@app.on_event("startup")
async def startup_event():
    load_tools_database()

# Models
class QueryRequest(BaseModel):
    query: str = Field(..., description="What the teacher wants to create or do")
    subject: Optional[str] = Field(None, description="Subject area (e.g., Math, Science)")
    grade_level: Optional[str] = Field(None, description="Grade level (e.g., elementary, middle, high)")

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
    query: str
    recommendations: List[ToolRecommendation]
    total_results: int

class HealthResponse(BaseModel):
    status: str
    mode: str
    tools_loaded: int
    message: str

# Helper functions
def search_tools(query: str, subject: Optional[str] = None, grade_level: Optional[str] = None) -> List[Dict]:
    """
    Search tools using keyword matching and filters
    """
    query_lower = query.lower()
    results = []
    
    for tool in TOOLS_DB:
        score = 0
        
        # Keyword matching in name, description, tags, category
        if any(word in tool['name'].lower() for word in query_lower.split()):
            score += 3
        if any(word in tool['description'].lower() for word in query_lower.split()):
            score += 2
        if any(word in ' '.join(tool['tags']).lower() for word in query_lower.split()):
            score += 2
        if any(word in tool['category'].lower() for word in query_lower.split()):
            score += 1
            
        # Category-specific matching
        if 'quiz' in query_lower or 'test' in query_lower or 'assessment' in query_lower:
            if tool['category'] == 'quiz_creation':
                score += 5
        if 'lesson' in query_lower or 'plan' in query_lower:
            if tool['category'] == 'lesson_planning':
                score += 5
        if 'video' in query_lower:
            if tool['category'] == 'video_lessons':
                score += 5
        if 'collaborate' in query_lower or 'discussion' in query_lower:
            if tool['category'] == 'collaboration':
                score += 5
        if 'worksheet' in query_lower or 'design' in query_lower or 'graphic' in query_lower:
            if 'canva' in tool['id']:
                score += 5
        if 'ai' in query_lower or 'chatgpt' in query_lower or 'artificial intelligence' in query_lower:
            if 'ai' in tool['tags']:
                score += 5
                
        # Subject filter
        if subject and tool['subject'] != 'all':
            if subject.lower() != tool['subject'].lower():
                continue
                
        # Grade level filter
        if grade_level and tool['grade_level'] != 'all':
            if grade_level.lower() not in tool['grade_level'].lower():
                continue
        
        if score > 0:
            results.append({**tool, 'score': score})
    
    # Sort by score (highest first) and return top results
    results.sort(key=lambda x: x['score'], reverse=True)
    
    # If no matches, return popular defaults
    if not results:
        logger.info("No specific matches, returning popular tools")
        return [tool for tool in TOOLS_DB[:5]]
    
    return results[:10]  # Return top 10

def format_tool_response(tool: Dict) -> Dict:
    """Format tool data for API response"""
    return {
        "id": tool['id'],
        "name": tool['name'],
        "description": tool['description'],
        "category": tool['category'],
        "url": tool['url'],
        "is_free": tool['is_free'],
        "steps": [
            {"title": step['title'], "description": step['description']}
            for step in tool.get('steps', [])
        ],
        "prompt_templates": [
            {
                "title": pt['title'],
                "description": pt['description'],
                "template": pt['template']
            }
            for pt in tool.get('prompt_templates', [])
        ],
        "tags": tool.get('tags', [])
    }

# API Endpoints
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "B-Learnix AI - AI Tool Recommendation Platform for Educators",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/api/v1/health", response_model=HealthResponse, tags=["Health"])
def health():
    return {
        "status": "healthy",
        "mode": "production",
        "tools_loaded": len(TOOLS_DB),
        "message": f"Running with {len(TOOLS_DB)} AI tools loaded"
    }

@app.post("/api/v1/query", response_model=QueryResponse, tags=["Query"])
def query(request: QueryRequest):
    """
    Get AI tool recommendations based on teacher's query
    """
    try:
        logger.info(f"Query received: {request.query}")
        
        if not request.query or len(request.query.strip()) < 3:
            raise HTTPException(status_code=400, detail="Query must be at least 3 characters")
        
        # Search tools
        matching_tools = search_tools(
            request.query,
            request.subject,
            request.grade_level
        )
        
        # Format response
        recommendations = [format_tool_response(tool) for tool in matching_tools]
        
        logger.info(f"Returning {len(recommendations)} recommendations")
        
        return {
            "query": request.query,
            "recommendations": recommendations,
            "total_results": len(recommendations)
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.get("/api/v1/tools", tags=["Tools"])
def get_all_tools(
    category: Optional[str] = None,
    subject: Optional[str] = None,
    is_free: Optional[bool] = None
):
    """
    Get all available tools with optional filters
    """
    try:
        filtered_tools = TOOLS_DB
        
        if category:
            filtered_tools = [t for t in filtered_tools if t['category'] == category]
        if subject:
            filtered_tools = [t for t in filtered_tools if t['subject'] == 'all' or t['subject'] == subject]
        if is_free is not None:
            filtered_tools = [t for t in filtered_tools if t['is_free'] == is_free]
        
        return {
            "tools": [format_tool_response(tool) for tool in filtered_tools],
            "total": len(filtered_tools)
        }
    except Exception as e:
        logger.error(f"Error getting tools: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/tools/{tool_id}", tags=["Tools"])
def get_tool(tool_id: str):
    """
    Get details for a specific tool
    """
    tool = next((t for t in TOOLS_DB if t['id'] == tool_id), None)
    
    if not tool:
        raise HTTPException(status_code=404, detail=f"Tool not found: {tool_id}")
    
    return format_tool_response(tool)

@app.get("/api/v1/categories", tags=["Categories"])
def get_categories():
    """
    Get all available tool categories
    """
    categories = list(set(tool['category'] for tool in TOOLS_DB))
    return {
        "categories": sorted(categories),
        "total": len(categories)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
