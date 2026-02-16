"""API V1 routes"""
from fastapi import APIRouter
from app.api.v1 import health, query

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(query.router, tags=["Query"])

__all__ = ["api_router"]
