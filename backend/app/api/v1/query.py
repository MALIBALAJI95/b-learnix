from fastapi import APIRouter, HTTPException, status
from app.models.schemas import QueryRequest, QueryResponse, ToolRecommendation, LessonCopilotResponse
from app.services.rag_service import rag_service
from datetime import datetime
import time
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/query")

@router.post("", response_model=QueryResponse, status_code=status.HTTP_200_OK)
async def process_query(request: QueryRequest):
    """
    Process teacher query and return AI tool recommendations
    
    This endpoint uses Retrieval-Augmented Generation (RAG) to:
    1. Search the knowledge base for relevant AI tools
    2. Generate context-aware recommendations
    3. Provide step-by-step instructions and prompt templates
    """
    try:
        result = await rag_service.process_query(
            query=request.query,
            subject=request.subject,
            grade_level=request.grade_level
        )
        
        # Convert recommendations to Pydantic models
        recommendations = [
            ToolRecommendation(**rec) for rec in result.get("recommendations", [])
        ]
        
        response = QueryResponse(
            query=result["query"],
            recommendations=recommendations,
            lesson_copilot=LessonCopilotResponse(**result["lesson_copilot"]) if result.get("lesson_copilot") else None,
            processing_time=result["processing_time"],
            timestamp=datetime.utcnow()
        )
        
        logger.info(f"Query processed: {len(recommendations)} tools recommended")
        return response
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except RuntimeError as e:
        logger.error(f"Service error: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service temporarily unavailable. Please try again."
        )
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while processing your query"
        )
