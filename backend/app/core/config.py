from pydantic_settings import BaseSettings
from pydantic import ConfigDict, Field, field_validator
from typing import List, Optional
import os
import warnings

class Settings(BaseSettings):
    """
    Production-Ready Application Settings
    
    Environment Variables:
    - Copy .env.example to .env for development
    - Copy .env.production.example to .env.production for production
    - Use: ENV=production python -m uvicorn app.main:app
    """
    
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
        validate_default=True
    )
    
    # ============================================
    # APPLICATION INFO
    # ============================================
    APP_NAME: str = "B-Learnix AI"
    VERSION: str = "1.0.0"
    ENV: str = Field(default="development", description="development, staging, or production")
    DEBUG: bool = Field(default=False, description="Disable in production")
    API_V1_PREFIX: str = "/api/v1"
    
    # ============================================
    # SECURITY
    # ============================================
    SECRET_KEY: str = Field(
        default="change-me",
        min_length=32,
        description="Minimum 32 characters. Generate with: python -c 'import secrets; print(secrets.token_urlsafe(32))'"
    )
    BACKEND_API_KEY: Optional[str] = Field(
        default=None,
        description="API key for backend authentication"
    )
    ENABLE_HSTS: bool = Field(default=False, description="Enable HTTP Strict Transport Security")
    MAX_AGE: int = Field(default=31536000, description="HSTS max age in seconds (1 year default)")
    
    # ============================================
    # VECTOR DATABASE (QDRANT)
    # ============================================
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    QDRANT_COLLECTION: str = "ai_tools_knowledge_base"
    VECTOR_DIMENSION: int = 384
    QDRANT_API_KEY: Optional[str] = None
    
    # ============================================
    # LLM CONFIGURATION
    # ============================================
    LLM_MODEL: str = "microsoft/phi-2"
    LLM_DEVICE: str = Field(default="cpu", description="cpu or cuda")
    LLM_TEMPERATURE: float = Field(default=0.3, ge=0.0, le=1.0)
    LLM_MAX_TOKENS: int = Field(default=512, gt=0)
    LLM_TIMEOUT: int = Field(default=30, description="Timeout in seconds")
    
    # ============================================
    # EMBEDDING MODEL
    # ============================================
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_BATCH_SIZE: int = Field(default=32, gt=0)
    
    # ============================================
    # RAG CONFIGURATION
    # ============================================
    TOP_K_RETRIEVAL: int = Field(default=5, gt=0)
    SIMILARITY_THRESHOLD: float = Field(default=0.7, ge=0.0, le=1.0)
    
    # ============================================
    # RATE LIMITING
    # ============================================
    RATE_LIMIT_PER_MINUTE: int = Field(default=60, gt=0)
    RATE_LIMIT_ENABLED: bool = Field(default=True)
    
    # ============================================
    # LOGGING
    # ============================================
    LOG_LEVEL: str = Field(default="INFO", description="DEBUG, INFO, WARNING, ERROR, CRITICAL")
    LOG_FORMAT: str = Field(default="text", description="text or json")
    LOG_DESTINATION: str = Field(default="console", description="console, file, or external service")
    
    # ============================================
    # SECURITY HEADERS
    # ============================================
    ENABLE_X_FRAME_OPTIONS: bool = True
    ENABLE_CONTENT_SECURITY_POLICY: bool = True
    ENABLE_X_CONTENT_TYPE_OPTIONS: bool = True
    
    @property
    def allowed_origins(self) -> List[str]:
        """Parse allowed origins from environment"""
        if self.DEBUG:
            default_origins = "http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173"
        else:
            # Production - no defaults, must be explicitly configured
            default_origins = ""
        
        origins_str = os.getenv("ALLOWED_ORIGINS", default_origins)
        return [origin.strip() for origin in origins_str.split(",") if origin.strip()]
    
    @field_validator("ENV")
    @classmethod
    def validate_env(cls, v: str) -> str:
        """Validate environment"""
        valid_envs = {"development", "staging", "production"}
        if v not in valid_envs:
            raise ValueError(f"ENV must be one of {valid_envs}")
        return v
    
    @field_validator("SECRET_KEY")
    @classmethod
    def validate_secret_key(cls, v: str, info) -> str:
        """Validate secret key is production-ready"""
        env = info.data.get("ENV", "development")
        
        # Check if using default/weak key
        if v == "change-me" or v == "your-secret-key-change-in-production":
            if env == "production":
                raise ValueError(
                    "❌ SECURITY ERROR: SECRET_KEY must be changed for production!\n"
                    "Generate a new key with:\n"
                    "python -c \"import secrets; print(secrets.token_urlsafe(32))\""
                )
            else:
                warnings.warn(
                    "⚠️ WARNING: Using default SECRET_KEY. Change for production.",
                    RuntimeWarning
                )
        
        if len(v) < 32:
            raise ValueError("SECRET_KEY must be at least 32 characters long")
        
        return v
    
    @field_validator("DEBUG")
    @classmethod
    def validate_debug(cls, v: bool, info) -> bool:
        """Ensure DEBUG is disabled in production"""
        env = info.data.get("ENV", "development")
        
        if v and env == "production":
            raise ValueError("❌ SECURITY ERROR: DEBUG must be False in production!")
        
        if v and env == "staging":
            warnings.warn(
                "⚠️ WARNING: DEBUG is enabled in staging environment",
                RuntimeWarning
            )
        
        return v
    
    @field_validator("ALLOWED_ORIGINS")
    @classmethod
    def validate_origins(cls, v: List[str], info) -> List[str]:
        """Validate CORS origins are production-safe"""
        env = info.data.get("ENV", "development")
        
        # Check for wildcards in production
        if env == "production":
            for origin in v:
                if "*" in origin or origin == "*":
                    raise ValueError(
                        "❌ SECURITY ERROR: Wildcard CORS origins not allowed in production!"
                    )
        
        return v
    
    def validate_production_settings(self) -> List[str]:
        """Check all production requirements"""
        errors = []
        
        if self.ENV == "production":
            # Security checks
            if self.DEBUG:
                errors.append("DEBUG must be False")
            if self.SECRET_KEY in ["change-me", "your-secret-key-change-in-production"]:
                errors.append("SECRET_KEY not configured")
            if not self.ALLOWED_ORIGINS:
                errors.append("ALLOWED_ORIGINS not configured")
            if self.ENABLE_HSTS is False:
                errors.append("HSTS should be enabled (ENABLE_HSTS=True)")
            if self.QDRANT_HOST == "localhost":
                errors.append("QDRANT_HOST should not be localhost in production")
        
        return errors

# Load settings based on environment
settings = Settings()