from typing import Optional
from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader, HTTPBearer, HTTPAuthCredentials
from app.core.config import settings
import logging
import secrets

logger = logging.getLogger(__name__)

# ============================================
# API KEY AUTHENTICATION
# ============================================

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)

async def verify_api_key(api_key: Optional[str] = Security(api_key_header)) -> bool:
    """
    Verify API key for authenticated endpoints.
    
    Usage:
    @router.post("/protected")
    async def protected_endpoint(verified: bool = Depends(verify_api_key)):
        ...
    
    Requirements:
    - Set BACKEND_API_KEY in .env file
    - Include header: X-API-Key: <your-api-key>
    """
    
    # If no API key is configured, allow (development mode)
    if not settings.BACKEND_API_KEY:
        if settings.DEBUG:
            logger.warning("⚠️ No BACKEND_API_KEY configured - API is open in development")
            return True
        else:
            logger.error("❌ BACKEND_API_KEY not configured but DEBUG=False (production)")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="API Key not configured"
            )
    
    # Check if API key provided
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key required (header: X-API-Key)"
        )
    
    # Validate API key using constant-time comparison (prevent timing attacks)
    if not secrets.compare_digest(api_key, settings.BACKEND_API_KEY):
        logger.warning(f"Invalid API key attempt from endpoint")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API Key"
        )
    
    logger.debug("✅ API Key validated")
    return True

# ============================================
# BEARER TOKEN AUTHENTICATION
# ============================================

http_bearer = HTTPBearer(auto_error=False)

async def verify_bearer_token(credentials: Optional[HTTPAuthCredentials] = Security(http_bearer)) -> str:
    """
    Verify Bearer token authentication.
    
    Usage:
    @router.post("/protected")
    async def protected_endpoint(token: str = Depends(verify_bearer_token)):
        ...
    
    Include header: Authorization: Bearer <token>
    """
    
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Bearer token required"
        )
    
    # TODO: Implement JWT validation with PyJWT
    # For now, accept any bearer token if configured
    if settings.DEBUG:
        logger.debug(f"Bearer token accepted in debug mode")
        return credentials.credentials
    
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Bearer token authentication not yet implemented for production"
    )

# ============================================
# RATE LIMITING
# ============================================

from collections import defaultdict
from datetime import datetime, timedelta

# In-memory rate limiter (use Redis for production)
request_timestamps = defaultdict(list)

def check_rate_limit(client_ip: str) -> bool:
    """
    Check if client exceeded rate limit.
    
    Note: This is an in-memory implementation. For production, use Redis!
    
    Usage:
    @app.middleware("http")
    async def rate_limit_middleware(request: Request, call_next):
        client_ip = request.client.host
        if not check_rate_limit(client_ip):
            return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})
        return await call_next(request)
    """
    
    if not settings.RATE_LIMIT_ENABLED:
        return True
    
    now = datetime.utcnow()
    one_minute_ago = now - timedelta(minutes=1)
    
    # Clean old timestamps
    request_timestamps[client_ip] = [
        ts for ts in request_timestamps[client_ip]
        if ts > one_minute_ago
    ]
    
    # Check if over limit
    if len(request_timestamps[client_ip]) >= settings.RATE_LIMIT_PER_MINUTE:
        logger.warning(f"Rate limit exceeded for IP: {client_ip}")
        return False
    
    # Add current request
    request_timestamps[client_ip].append(now)
    return True

# ============================================
# SECURITY HEADERS
# ============================================

def get_security_headers() -> dict:
    """Get security headers to add to all responses"""
    headers = {}
    
    if settings.ENABLE_X_FRAME_OPTIONS:
        headers["X-Frame-Options"] = "DENY"
    
    if settings.ENABLE_X_CONTENT_TYPE_OPTIONS:
        headers["X-Content-Type-Options"] = "nosniff"
    
    if settings.ENABLE_CONTENT_SECURITY_POLICY:
        headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"
    
    if settings.ENABLE_HSTS and not settings.DEBUG:
        headers["Strict-Transport-Security"] = f"max-age={settings.MAX_AGE}; includeSubDomains"
    
    return headers

# ============================================
# UTILITIES
# ============================================

def generate_api_key(length: int = 32) -> str:
    """Generate a secure random API key"""
    return secrets.token_urlsafe(length)

def validate_production_readiness() -> list:
    """Check security settings before production deployment"""
    errors = settings.validate_production_settings()
    
    if errors:
        logger.error("❌ Production validation failed:")
        for error in errors:
            logger.error(f"  - {error}")
    
    return errors