from qdrant_client import QdrantClient
from qdrant_client.http.models import (
    VectorParams, Distance, PointStruct, Filter, FieldCondition, MatchValue
)
from typing import List, Dict, Any, Optional
import uuid
import logging
from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class VectorStoreService:
    """Service for vector database operations using Qdrant"""
    
    def __init__(self, host: Optional[str] = None, port: Optional[int] = None):
        self.host = host or settings.QDRANT_HOST
        self.port = port or settings.QDRANT_PORT
        self.collection_name = settings.QDRANT_COLLECTION
        self.vector_size = settings.VECTOR_DIMENSION
        self.client: Optional[QdrantClient] = None
    
    async def initialize(self):
        """Connect to Qdrant and create collection if needed"""
        try:
            # Support in-memory mode for development
            if self.host == ":memory:":
                logger.info("Using Qdrant in-memory mode for development")
                self.client = QdrantClient(location=":memory:")
            else:
                logger.info(f"Connecting to Qdrant at {self.host}:{self.port}")
                self.client = QdrantClient(host=self.host, port=self.port)
            
            # Check if collection exists
            try:
                self.client.get_collection(self.collection_name)
                logger.info(f"✅ Connected to collection: {self.collection_name}")
            except Exception:
                # Create collection if it doesn't exist
                logger.info(f"Creating collection: {self.collection_name}")
                self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=self.vector_size,
                        distance=Distance.COSINE
                    )
                )
                logger.info(f"✅ Collection created: {self.collection_name}")
        
        except Exception as e:
            logger.error(f"❌ Failed to connect to Qdrant: {e}")
            raise RuntimeError(f"Failed to connect to Qdrant: {e}")
    
    async def add_documents(
        self,
        embeddings: List[List[float]],
        payloads: List[Dict[str, Any]]
    ) -> List[str]:
        """Add documents with embeddings to vector store"""
        if self.client is None:
            raise RuntimeError("Vector store not initialized")
        
        try:
            points = []
            doc_ids = []
            
            for emb, payload in zip(embeddings, payloads):
                doc_id = str(uuid.uuid4())
                doc_ids.append(doc_id)
                
                points.append(
                    PointStruct(
                        id=hash(doc_id) % (10 ** 8),  # Convert to positive int
                        vector=emb,
                        payload=payload
                    )
                )
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )
            
            logger.info(f"✅ Added {len(points)} documents to vector store")
            return doc_ids
        
        except Exception as e:
            logger.error(f"Error adding documents: {e}")
            raise
    
    async def search(
        self,
        query_embedding: List[float],
        top_k: int = 5,
        filters: Optional[Dict[str, str]] = None
    ) -> List[Dict[str, Any]]:
        """Search for similar documents"""
        if self.client is None:
            raise RuntimeError("Vector store not initialized")
        
        try:
            query_filter = None
            if filters:
                conditions = []
                for key, value in filters.items():
                    conditions.append(
                        FieldCondition(
                            key=f"payload.{key}",
                            match=MatchValue(value=value)
                        )
                    )
                if conditions:
                    query_filter = Filter(must=conditions)
            
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_embedding,
                query_filter=query_filter,
                limit=top_k
            )
            
            return [
                {
                    "id": result.id,
                    "score": result.score,
                    "payload": result.payload
                }
                for result in results
            ]
        
        except Exception as e:
            logger.error(f"Error searching documents: {e}")
            raise
    
    async def delete_all(self):
        """Delete all documents from collection (for testing)"""
        if self.client is None:
            raise RuntimeError("Vector store not initialized")
        
        try:
            self.client.delete_collection(self.collection_name)
            await self.initialize()
            logger.info(f"✅ Cleared collection: {self.collection_name}")
        except Exception as e:
            logger.error(f"Error deleting collection: {e}")
            raise
    
    async def close(self):
        """Close connection"""
        if self.client is not None:
            self.client.close()
            self.client = None
            logger.info("Vector store connection closed")

# Singleton instance
vector_store_service = VectorStoreService()
