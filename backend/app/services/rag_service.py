from typing import List, Dict, Any
from fastapi import HTTPException
from .embedding_service import EmbeddingService
from .llm_service import LLMService
from ..utils.vector_store import VectorStore

class RAGService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.llm_service = LLMService()
        self.vector_store = VectorStore()

    def retrieve_documents(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        embeddings = self.embedding_service.generate_embeddings(query)
        documents = self.vector_store.query(embeddings, top_k)
        if not documents:
            raise HTTPException(status_code=404, detail="No documents found.")
        return documents

    def generate_response(self, query: str) -> str:
        documents = self.retrieve_documents(query)
        context = " ".join(doc['content'] for doc in documents)
        response = self.llm_service.generate_response(query, context)
        return response

rag_service = RAGService()