from fastapi import APIRouter
from app.api.v1.endpoints import health, betting, auth

api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(health.router, prefix="/health", tags=["health"])
api_router.include_router(betting.router, prefix="/betting", tags=["betting"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
