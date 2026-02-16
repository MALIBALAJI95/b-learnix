from fastapi import APIRouter, status
from app.models.schemas import HealthResponse, HealthStatus, ServiceStatus
from app.core.config import settings
from app.services.vector_store_service import vector_store_service
from app.services.embedding_service import embedding_service
from app.services.llm_service import llm_service
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/health")

@router.get("", response_model=HealthResponse, status_code=status.HTTP_200_OK)
async def health_check():
    """
    Comprehensive health check of all services
    """
    services = []
    
    # Check API
    services.append(ServiceStatus(
        name="api",
        status=HealthStatus.HEALTHY,
        message="API operational"
    ))
    
    # Check Vector DB
    vector_db_status = HealthStatus.HEALTHY if vector_store_service.client else HealthStatus.DEGRADED
    services.append(ServiceStatus(
        name="vector_db",
        status=vector_db_status,
        message="Qdrant connected" if vector_store_service.client else "Not initialized"
    ))
    
    # Check Embedding Model
    embedding_status = HealthStatus.HEALTHY if embedding_service.model else HealthStatus.DEGRADED
    services.append(ServiceStatus(
        name="embedding_model",
        status=embedding_status,
        message="Loaded" if embedding_service.model else "Not loaded"
    ))
    
    # Check LLM
    llm_status = HealthStatus.HEALTHY if llm_service.model else HealthStatus.DEGRADED
    services.append(ServiceStatus(
        name="llm",
        status=llm_status,
        message="Loaded" if llm_service.model else "Not loaded"
    ))
    
    # Determine overall status
    overall_status = HealthStatus.HEALTHY
    if any(s.status == HealthStatus.UNHEALTHY for s in services):
        overall_status = HealthStatus.UNHEALTHY
    elif any(s.status == HealthStatus.DEGRADED for s in services):
        overall_status = HealthStatus.DEGRADED
    
    return HealthResponse(
        status=overall_status,
        version=settings.VERSION,
        timestamp=datetime.utcnow(),
        services=services
    )

@router.get("/ready", status_code=status.HTTP_200_OK)
async def readiness():
    """Kubernetes readiness probe"""
    all_ready = (
        vector_store_service.client is not None and
        embedding_service.model is not None
    )
    return {"ready": all_ready}

@router.get("/live", status_code=status.HTTP_200_OK)
async def liveness():
    """Kubernetes liveness probe"""
    return {"alive": True}
