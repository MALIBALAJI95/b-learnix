from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.rag_service import RagService

router = APIRouter()
rag_service = RagService()

class ChatRequest(BaseModel):
    user_input: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response_text = await rag_service.generate_response(request.user_input)
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))