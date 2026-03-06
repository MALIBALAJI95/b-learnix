from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.config import settings
from app.core.security import get_security_headers, check_rate_limit, validate_production_readiness
from app.api.v1 import api_router
from app.services.rag_service import rag_service
from app.utils.logger import setup_logger
from datetime import datetime
import logging

# Setup logging
logger = setup_logger(__name__)

# ============================================
# FASTAPI APP INITIALIZATION
# ============================================

# Disable docs/redoc in production
docs_url = "/docs" if settings.DEBUG else None
redoc_url = "/redoc" if settings.DEBUG else None
openapi_url = "/openapi.json" if settings.DEBUG else None

app = FastAPI(
    title=settings.APP_NAME,
    description="AI Tool Navigator for Teachers - Helping educators find free AI tools",
    version=settings.VERSION,
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url
)

# ============================================
# MIDDLEWARE STACK
# ============================================

# 1. CORS Middleware (most important to add first)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
    max_age=600  # 10 minutes
)

# 2. Trusted Host Middleware (only in production)
if not settings.DEBUG:
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=settings.allowed_origins
    )

# ============================================
# CUSTOM EXCEPTION HANDLERS
# ============================================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors"""
    logger.error(f"Validation error: {exc.errors()}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Invalid request. Please check your input.",
            "errors": exc.errors() if settings.DEBUG else None,
            "timestamp": datetime.utcnow().isoformat()
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle unexpected errors - don't expose details in production"""
    logger.error(f"Unexpected error: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "An unexpected error occurred" if not settings.DEBUG else str(exc),
            "timestamp": datetime.utcnow().isoformat()
        }
    )

# ============================================
# STARTUP & SHUTDOWN EVENTS
# ============================================

@app.on_event("startup")
async def startup_event():
    """Initialize services and validate production settings"""
    logger.info("=" * 60)
    logger.info(f"🚀 Starting {settings.APP_NAME} v{settings.VERSION}")
    logger.info(f"Environment: {settings.ENV.upper()}")
    logger.info(f"Debug Mode: {settings.DEBUG}")
    logger.info("=" * 60)
    
    # Validate production settings
    if settings.ENV == "production":
        errors = validate_production_readiness()
        if errors:
            logger.critical("❌ PRODUCTION VALIDATION FAILED - Startup aborted")
            raise RuntimeError(f"Production validation failed: {errors}")
        logger.info("✅ Production validation passed")
    
    try:
        await rag_service.initialize()
        logger.info("✅ Application startup complete")
    except Exception as e:
        logger.error(f"❌ Startup failed: {e}")
        raise

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("🛑 Shutting down application...")
    
    try:
        from app.services.embedding_service import embedding_service
        from app.services.llm_service import llm_service
        from app.services.vector_store_service import vector_store_service
        
        await embedding_service.close()
        await llm_service.close()
        await vector_store_service.close()
        
        logger.info("✅ Application shutdown complete")
    except Exception as e:
        logger.error(f"Error during shutdown: {e}")

# ============================================
# MIDDLEWARE - REQUEST PROCESSING
# ============================================

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    """Add security headers to all responses"""
    response = await call_next(request)
    
    # Add security headers
    security_headers = get_security_headers()
    for header_name, header_value in security_headers.items():
        response.headers[header_name] = header_value
    
    return response

@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all requests with timing"""
    start_time = datetime.utcnow()
    client_ip = request.client.host if request.client else "unknown"
    
    # Check rate limit
    if not check_rate_limit(client_ip):
        logger.warning(f"Rate limit exceeded for {client_ip}")
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content={"detail": "Rate limit exceeded. Max requests per minute: " + str(settings.RATE_LIMIT_PER_MINUTE)}
        )
    
    # Process request
    response = await call_next(request)
    process_time = (datetime.utcnow() - start_time).total_seconds()
    
    # Log request
    log_msg = (
        f"{request.method} {request.url.path} | "
        f"Status: {response.status_code} | "
        f"IP: {client_ip} | "
        f"Time: {process_time:.3f}s"
    )
    
    if response.status_code >= 500:
        logger.error(log_msg)
    elif response.status_code >= 400:
        logger.warning(log_msg)
    else:
        logger.debug(log_msg)
    
    response.headers["X-Process-Time"] = str(process_time)
    return response

# ============================================
# API ROUTERS
# ============================================

app.include_router(api_router, prefix=settings.API_V1_PREFIX)

# ============================================
# ROOT ENDPOINT
# ============================================

@app.get("/", tags=["Root"])
async def root():
    """API information and health check"""
    return {
        "name": settings.APP_NAME,
        "version": settings.VERSION,
        "environment": settings.ENV,
        "description": "AI Tool Navigator for Teachers",
        "docs": "/docs" if settings.DEBUG else None,
        "health": f"{settings.API_V1_PREFIX}/health",
        "status": "operational"
    }

# ============================================
# STANDALONE EXECUTION
# ============================================

if __name__ == "__main__":
    import uvicorn
    
    # Production vs Development Configuration
    if settings.ENV == "production":
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            reload=False,
            log_level="info",
            access_log=True,
            workers=4  # Multiple workers for production
        )
    else:
        uvicorn.run(
            "app.main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="debug"
        )