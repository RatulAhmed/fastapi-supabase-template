from typing import Generator
from fastapi import Depends, HTTPException, status
from app.services.betting import BettingService
from app.core.security import get_current_user

# Service dependencies
def get_betting_service() -> BettingService:
    """Get betting service instance."""
    return BettingService()

# Authentication dependencies (optional for now)
async def get_current_user_optional(current_user = Depends(get_current_user)):
    """Get current user (optional dependency for endpoints that can work with or without auth)."""
    return current_user
