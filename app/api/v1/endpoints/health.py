from fastapi import APIRouter, HTTPException, status
from app.models.schemas import HealthResponse
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()


@router.get("/", response_model=HealthResponse, tags=["health"])
async def health_check():
    """Health check endpoint for monitoring."""
    logger.info("Health check requested")
    return HealthResponse(
        status="healthy",
        service="against-the-spread-api"
    )


@router.get("/detailed", response_model=HealthResponse, tags=["health"])
async def detailed_health_check():
    """Detailed health check with additional checks."""
    logger.info("Detailed health check requested")
    
    # Add additional health checks here in production
    # e.g., database connectivity, external service health, etc.
    
    return HealthResponse(
        status="healthy",
        service="against-the-spread-api"
    )
