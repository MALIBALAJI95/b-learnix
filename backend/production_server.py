"""
Production backend with JSON-based AI tools database.
This version provides full API functionality without requiring ML dependencies.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

TOOLS_DB_PATH = Path(__file__).parent / "data" / "ai_tools.json"
TOOLS_DB: List[Dict] = []


def load_tools_database() -> None:
    """Load AI tools from JSON file."""
    global TOOLS_DB
    try:
        with open(TOOLS_DB_PATH, "r", encoding="utf-8") as f:
            TOOLS_DB = json.load(f)
        logger.info("Loaded %s AI tools from database", len(TOOLS_DB))
    except Exception as exc:
        logger.error("Error loading tools database: %s", exc)
        TOOLS_DB = []


@app.on_event("startup")
async def startup_event() -> None:
    load_tools_database()


class QueryRequest(BaseModel):
    query: str = Field(..., description="What the teacher wants to create or do")
    subject: Optional[str] = Field(None, description="Subject area")
    grade_level: Optional[str] = Field(None, description="Grade level")
    goal: Optional[str] = Field(None, description="Lesson plan / Activity / Assessment")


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


class ClassroomActivity(BaseModel):
    title: str
    duration: str
    steps: List[str]
    materials: List[str]
    learning_outcomes: List[str]


class TeacherGuidance(BaseModel):
    grade_level: str
    subject: str
    goal: str
    best_tool_name: str
    why_this_tool: str
    how_to_use_in_class: List[str]
    required_prompt: str
    classroom_activity: ClassroomActivity


class QueryResponse(BaseModel):
    query: str
    recommendations: List[ToolRecommendation]
    total_results: int
    teacher_guidance: Optional[TeacherGuidance] = None


class HealthResponse(BaseModel):
    status: str
    mode: str
    tools_loaded: int
    message: str


def _normalize(text: Optional[str]) -> str:
    if not text:
        return ""
    return text.strip().lower().replace("-", " ")


def _infer_goal(query: str, goal: Optional[str]) -> str:
    if goal and goal.strip():
        return goal.strip()

    query_lower = _normalize(query)
    if any(token in query_lower for token in ["quiz", "test", "assessment", "rubric"]):
        return "Assessment"
    if any(token in query_lower for token in ["activity", "engage", "discussion", "collabor"]):
        return "Activity"
    return "Lesson plan"


def _goal_keywords(goal: str) -> List[str]:
    goal_lower = _normalize(goal)
    if "assessment" in goal_lower:
        return ["quiz", "test", "assessment", "evaluation", "rubric"]
    if "activity" in goal_lower:
        return ["activity", "interactive", "engagement", "collaboration", "discussion"]
    return ["lesson", "plan", "content", "presentation", "worksheet"]


def _grade_keywords(grade_level: str) -> List[str]:
    grade_lower = _normalize(grade_level)
    if any(token in grade_lower for token in ["primary", "elementary", "grade 1", "grade 2", "grade 3", "grade 4", "grade 5"]):
        return ["visual", "interactive", "gamification"]
    if any(token in grade_lower for token in ["middle", "grade 6", "grade 7", "grade 8"]):
        return ["interactive", "discussion", "collaboration"]
    return ["analysis", "assessment", "independent"]


def _expand_query(query: str, goal: str) -> str:
    query_synonyms = {
        "ppt": ["presentation", "powerpoint", "slides", "slideshow"],
        "doc": ["document", "writing", "essay", "text"],
        "vid": ["video", "video lesson", "film"],
        "quiz": ["test", "assessment", "evaluation", "exam"],
        "collab": ["collaborate", "collaboration", "group", "teamwork"],
        "ws": ["worksheet", "handout", "practice"],
        "rubric": ["grading", "scoring", "evaluation", "criteria"],
        "hw": ["homework", "assignment"],
        "lms": ["learning management", "classroom management"],
        "tutor": ["tutoring", "help", "support", "ai assistant"],
    }

    query_expanded = _normalize(query)
    for key, synonyms in query_synonyms.items():
        if key in query_expanded:
            query_expanded += " " + " ".join(synonyms)

    query_expanded += " " + " ".join(_goal_keywords(goal))
    return query_expanded.strip()


def search_tools(
    query: str,
    subject: Optional[str] = None,
    grade_level: Optional[str] = None,
    goal: Optional[str] = None,
) -> List[Dict]:
    """Search tools using selective relevance scoring with teacher context."""
    effective_goal = _infer_goal(query, goal)
    query_text = _expand_query(query, effective_goal)
    query_words = set(query_text.split())

    goal_lower = _normalize(effective_goal)
    subject_lower = _normalize(subject)
    grade_lower = _normalize(grade_level)

    results: List[Dict] = []

    for tool in TOOLS_DB:
        score = 0
        name_lower = _normalize(tool.get("name", ""))
        desc_lower = _normalize(tool.get("description", ""))
        category_lower = _normalize(tool.get("category", ""))
        tags_lower = [_normalize(tag) for tag in tool.get("tags", [])]
        tags_text = " ".join(tags_lower)

        name_matches = sum(6 for word in query_words if word and word in name_lower)
        desc_matches = sum(3 for word in query_words if word and word in desc_lower)
        tag_matches = sum(4 for word in query_words if word and word in tags_text)
        category_matches = sum(2 for word in query_words if word and word in category_lower)

        score += name_matches + desc_matches + tag_matches + category_matches

        # Goal-based boosts.
        if "assessment" in goal_lower and category_lower == "quiz_creation":
            score += 12
        if "activity" in goal_lower and category_lower == "collaboration":
            score += 12
        if "lesson" in goal_lower and category_lower == "lesson_planning":
            score += 12

        if any(token in query_text for token in ["presentation", "slides", "powerpoint", "ppt"]) and "canva" in tool.get("id", ""):
            score += 14

        if any(token in query_text for token in ["tutor", "assistant", "ai"]) and ("ai" in tags_text or "ai" in category_lower):
            score += 10

        # Grade-tuned small boost.
        for keyword in _grade_keywords(grade_level or ""):
            if keyword in tags_text or keyword in desc_lower:
                score += 2

        # Subject filter (strict if tool is subject-specific).
        tool_subject = _normalize(tool.get("subject", "all"))
        if subject_lower and tool_subject not in ["", "all"] and tool_subject != subject_lower:
            continue

        # Grade filter (strict if tool is grade-specific).
        tool_grade = _normalize(tool.get("grade_level", "all"))
        if grade_lower and tool_grade not in ["", "all"] and grade_lower not in tool_grade:
            continue

        # Free tools prioritized only if relevant.
        if tool.get("is_free", False) and score > 0:
            score += 2

        if score >= 9:
            results.append({**tool, "score": score})

    results.sort(key=lambda x: x["score"], reverse=True)

    if not results:
        return [tool for tool in TOOLS_DB[:3]]

    return results[:5]


def format_tool_response(tool: Dict) -> Dict:
    """Format tool data for API response."""
    return {
        "id": tool["id"],
        "name": tool["name"],
        "description": tool["description"],
        "category": tool["category"],
        "url": tool["url"],
        "is_free": tool["is_free"],
        "steps": [
            {"title": step["title"], "description": step["description"]}
            for step in tool.get("steps", [])
        ],
        "prompt_templates": [
            {
                "title": template["title"],
                "description": template["description"],
                "template": template["template"],
            }
            for template in tool.get("prompt_templates", [])
        ],
        "tags": tool.get("tags", []),
    }


def build_teacher_guidance(
    best_tool: Dict,
    query: str,
    subject: Optional[str],
    grade_level: Optional[str],
    goal: str,
) -> Dict:
    """Build classroom-ready guidance directly in normal query flow."""
    subject_text = subject or "General"
    grade_text = grade_level or "All Grades"
    goal_text = goal or "Lesson plan"

    prompt_template = ""
    if best_tool.get("prompt_templates"):
        prompt_template = best_tool["prompt_templates"][0].get("template", "")

    if not prompt_template:
        prompt_template = (
            f"Create a {goal_text.lower()} for {grade_text} {subject_text} students about {query}. "
            "Include objectives, 10-minute activity, assessment check, and rubric criteria."
        )

    required_prompt = (
        prompt_template
        .replace("{topic}", query)
        .replace("{subject}", subject_text)
        .replace("{grade_level}", grade_text)
        .replace("{type}", goal_text)
        .replace("{duration}", "45 minutes")
        .replace("{number}", "5")
    )

    if "activity" in _normalize(goal_text):
        activity = {
            "title": f"10-Minute {subject_text} Engagement Activity",
            "duration": "10 minutes",
            "steps": [
                "Introduce the concept in 1 minute with a quick hook.",
                f"Use {best_tool['name']} for a 5-minute student interaction.",
                "Run a 2-minute peer-share or response check.",
                "Close with a 2-minute exit check question.",
            ],
            "materials": ["Student devices", "Projector or board", f"{best_tool['name']} link"],
            "learning_outcomes": [
                f"Students explain the core idea of {query}.",
                "Students demonstrate understanding through a quick response.",
            ],
        }
    elif "assessment" in _normalize(goal_text):
        activity = {
            "title": f"10-Minute {subject_text} Quick Assessment",
            "duration": "10 minutes",
            "steps": [
                f"Launch a short quiz in {best_tool['name']}.",
                "Students complete 5 focused questions.",
                "Review top 2 misconceptions live.",
                "Assign one follow-up question for reflection.",
            ],
            "materials": ["Question set", "Student devices", "Answer review board"],
            "learning_outcomes": [
                "Measure immediate understanding of lesson objective.",
                "Identify students needing follow-up support.",
            ],
        }
    else:
        activity = {
            "title": f"10-Minute {subject_text} Lesson Starter",
            "duration": "10 minutes",
            "steps": [
                "Start with a 2-minute context question.",
                f"Present the concept using {best_tool['name']}.",
                "Students complete a guided mini-task.",
                "Check understanding with one summary prompt.",
            ],
            "materials": ["Teacher prompt", "Student response sheet", f"{best_tool['name']} resource"],
            "learning_outcomes": [
                f"Students build baseline understanding of {query}.",
                "Students connect concept to classroom objective.",
            ],
        }

    return {
        "grade_level": grade_text,
        "subject": subject_text,
        "goal": goal_text,
        "best_tool_name": best_tool["name"],
        "why_this_tool": best_tool["description"],
        "how_to_use_in_class": [
            "Open the tool and select a ready classroom template.",
            f"Customize it for {subject_text} and topic '{query}'.",
            "Run it in class and capture student output.",
            "Use outputs for quick reteach or extension.",
        ],
        "required_prompt": required_prompt,
        "classroom_activity": activity,
    }


@app.get("/", tags=["Root"])
def root() -> Dict[str, str]:
    return {
        "message": "B-Learnix AI - AI Tool Recommendation Platform for Educators",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/api/v1/health", response_model=HealthResponse, tags=["Health"])
def health() -> Dict[str, str]:
    return {
        "status": "healthy",
        "mode": "production",
        "tools_loaded": len(TOOLS_DB),
        "message": f"Running with {len(TOOLS_DB)} AI tools loaded",
    }


@app.post("/api/v1/query", response_model=QueryResponse, tags=["Query"])
def query(request: QueryRequest) -> Dict:
    """Get context-aware AI tool recommendations in the normal query flow."""
    try:
        if not request.query or len(request.query.strip()) < 3:
            raise HTTPException(status_code=400, detail="Query must be at least 3 characters")

        effective_goal = _infer_goal(request.query, request.goal)

        matching_tools = search_tools(
            query=request.query,
            subject=request.subject,
            grade_level=request.grade_level,
            goal=effective_goal,
        )

        recommendations = [format_tool_response(tool) for tool in matching_tools]

        teacher_guidance = None
        if matching_tools:
            teacher_guidance = build_teacher_guidance(
                best_tool=matching_tools[0],
                query=request.query,
                subject=request.subject,
                grade_level=request.grade_level,
                goal=effective_goal,
            )

        return {
            "query": request.query,
            "recommendations": recommendations,
            "total_results": len(recommendations),
            "teacher_guidance": teacher_guidance,
        }

    except HTTPException:
        raise
    except Exception as exc:
        logger.error("Error processing query: %s", exc)
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(exc)}")


@app.get("/api/v1/tools", tags=["Tools"])
def get_all_tools(
    category: Optional[str] = None,
    subject: Optional[str] = None,
    is_free: Optional[bool] = None,
) -> Dict:
    try:
        filtered_tools = TOOLS_DB

        if category:
            filtered_tools = [tool for tool in filtered_tools if tool["category"] == category]
        if subject:
            subject_lower = _normalize(subject)
            filtered_tools = [
                tool
                for tool in filtered_tools
                if _normalize(tool.get("subject", "all")) in ["all", "", subject_lower]
            ]
        if is_free is not None:
            filtered_tools = [tool for tool in filtered_tools if tool["is_free"] == is_free]

        return {
            "tools": [format_tool_response(tool) for tool in filtered_tools],
            "total": len(filtered_tools),
        }
    except Exception as exc:
        logger.error("Error getting tools: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc))


@app.get("/api/v1/tools/{tool_id}", tags=["Tools"])
def get_tool(tool_id: str) -> Dict:
    tool = next((tool for tool in TOOLS_DB if tool["id"] == tool_id), None)
    if not tool:
        raise HTTPException(status_code=404, detail=f"Tool not found: {tool_id}")
    return format_tool_response(tool)


@app.get("/api/v1/categories", tags=["Categories"])
def get_categories() -> Dict:
    categories = list(set(tool["category"] for tool in TOOLS_DB))
    return {
        "categories": sorted(categories),
        "total": len(categories),
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
