from typing import AsyncGenerator
from app.services.rag_service import rag_service

async def get_rag_service() -> AsyncGenerator:
    """Dependency injection for RAG service"""
    yield rag_service
