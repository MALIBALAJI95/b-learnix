from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
from enum import Enum
from datetime import datetime

# Enums
class ToolCategory(str, Enum):
    LESSON_PLANNING = "lesson_planning"
    WORKSHEET_GENERATION = "worksheet_generation"
    QUIZ_CREATION = "quiz_creation"
    PRESENTATION = "presentation"
    IMAGE_GENERATION = "image_generation"
    TEXT_TO_SPEECH = "text_to_speech"
    TRANSLATION = "translation"
    GRADING = "grading"
    FEEDBACK = "feedback"

class HealthStatus(str, Enum):
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    DEGRADED = "degraded"

# Health Check
class ServiceStatus(BaseModel):
    name: str
    status: HealthStatus
    message: Optional[str] = None

class HealthResponse(BaseModel):
    status: HealthStatus
    version: str
    timestamp: datetime
    services: List[ServiceStatus]

# Tool Recommendation Models
class Step(BaseModel):
    step_number: int
    instruction: str
    tips: Optional[str] = None

class PromptTemplate(BaseModel):
    template: str
    variables: List[str] = []
    example: str

class AITool(BaseModel):
    tool_id: str
    name: str
    description: str
    category: ToolCategory
    url: HttpUrl
    documentation_url: Optional[HttpUrl] = None
    is_free: bool = True
    tags: List[str] = []

class ToolRecommendation(BaseModel):
    tool: AITool
    relevance_score: float = Field(ge=0.0, le=1.0)
    reason: str
    steps: List[Step] = []
    prompt_templates: List[PromptTemplate] = []

# Query Models
class QueryRequest(BaseModel):
    query: str = Field(..., min_length=5, max_length=500, description="Teacher's question")
    subject: Optional[str] = Field(None, description="Subject area")
    grade_level: Optional[str] = Field(None, description="Grade level")
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "Create a science worksheet for Class 7",
                "subject": "science",
                "grade_level": "middle"
            }
        }

class QueryResponse(BaseModel):
    query: str
    recommendations: List[ToolRecommendation]
    processing_time: float
    timestamp: datetime
    
    class Config:
        json_schema_extra = {
            "example": {
                "query": "Create a science worksheet",
                "recommendations": [],
                "processing_time": 1.23,
                "timestamp": "2024-01-01T00:00:00"
            }
        }

# Error Response
class ErrorResponse(BaseModel):
    detail: str
    timestamp: datetime
    path: Optional[str] = None
    status_code: int = 500