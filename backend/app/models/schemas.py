from pydantic import BaseModel
from typing import List, Optional

class Document(BaseModel):
    id: str
    content: str
    metadata: Optional[dict] = None

class ChatMessage(BaseModel):
    user_id: str
    message: str

class ChatResponse(BaseModel):
    messages: List[ChatMessage]
    response: str

class QueryRequest(BaseModel):
    query: str
    user_id: str

class QueryResponse(BaseModel):
    results: List[Document]