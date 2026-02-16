from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import List
import os

class Settings(BaseSettings):
    """Application settings and configuration"""
    
    model_config = ConfigDict(env_file=".env", case_sensitive=True)
    
    # Application Info
    APP_NAME: str = "B-Learnix AI"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    
    # Vector Database (Qdrant)
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    QDRANT_COLLECTION: str = "ai_tools_knowledge_base"
    VECTOR_DIMENSION: int = 384
    
    # LLM Configuration
    LLM_MODEL: str = "mistralai/Mistral-7B-Instruct-v0.2"
    LLM_DEVICE: str = "cpu"
    LLM_TEMPERATURE: float = 0.3
    LLM_MAX_TOKENS: int = 512
    
    # Embedding Model
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    
    # RAG Configuration
    TOP_K_RETRIEVAL: int = 5
    SIMILARITY_THRESHOLD: float = 0.7
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = 60
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    @property
    def allowed_origins(self) -> List[str]:
        """Parse allowed origins from environment or defaults"""
        origins_str = os.getenv(
            "ALLOWED_ORIGINS", 
            "http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173"
        )
        return [origin.strip() for origin in origins_str.split(",") if origin.strip()]

settings = Settings()