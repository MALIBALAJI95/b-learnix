from sentence_transformers import SentenceTransformer
from typing import List, Optional
import logging
from app.core.config import settings
from app.utils.logger import setup_logger

logger = setup_logger(__name__)

class EmbeddingService:
    """Service for generating text embeddings using open-source models"""
    
    def __init__(self, model_name: Optional[str] = None):
        self.model_name = model_name or settings.EMBEDDING_MODEL
        self.model: Optional[SentenceTransformer] = None
        self.embedding_dim = settings.VECTOR_DIMENSION
    
    async def initialize(self):
        """Load embedding model"""
        if self.model is None:
            try:
                logger.info(f"Loading embedding model: {self.model_name}")
                self.model = SentenceTransformer(self.model_name)
                logger.info(f"✅ Embedding model loaded successfully")
            except Exception as e:
                logger.error(f"❌ Failed to load embedding model: {e}")
                raise RuntimeError(f"Failed to load embedding model: {e}")
    
    def encode(self, text: str) -> List[float]:
        """Encode single text to embedding"""
        if self.model is None:
            raise RuntimeError("Embedding model not initialized. Call initialize() first.")
        
        try:
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding.tolist()
        except Exception as e:
            logger.error(f"Error encoding text: {e}")
            raise
    
    def encode_batch(self, texts: List[str], batch_size: int = 32) -> List[List[float]]:
        """Encode multiple texts efficiently"""
        if self.model is None:
            raise RuntimeError("Embedding model not initialized. Call initialize() first.")
        
        try:
            embeddings = self.model.encode(
                texts,
                convert_to_numpy=True,
                batch_size=batch_size,
                show_progress_bar=False
            )
            return embeddings.tolist()
        except Exception as e:
            logger.error(f"Error encoding batch: {e}")
            raise
    
    def get_dimension(self) -> int:
        """Get embedding dimension"""
        return self.embedding_dim
    
    async def close(self):
        """Cleanup resources"""
        if self.model is not None:
            del self.model
            self.model = None
            logger.info("Embedding model unloaded")

# Singleton instance
embedding_service = EmbeddingService()