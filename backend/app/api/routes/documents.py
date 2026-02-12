from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.models.schemas import Document, DocumentResponse
from app.services.rag_service import RAGService

router = APIRouter()
rag_service = RAGService()

@router.post("/documents/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endswith(('.pdf', '.docx', '.txt')):
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF, DOCX, and TXT files are allowed.")
    
    content = await file.read()
    document = rag_service.process_document(content, file.filename)
    return DocumentResponse(document=document)

@router.get("/documents/retrieve", response_model=List[Document])
async def retrieve_documents(query: str):
    documents = rag_service.retrieve_documents(query)
    return documents