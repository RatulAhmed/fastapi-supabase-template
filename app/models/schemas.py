from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field
from pydantic import EmailStr


class HealthResponse(BaseModel):
    """Health check response model."""
    status: str = Field(..., description="Service status")
    service: str = Field(..., description="Service name")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Check timestamp")


class ErrorResponse(BaseModel):
    """Error response model."""
    detail: str = Field(..., description="Error message")
    error_code: Optional[str] = Field(None, description="Error code")


class BettingGame(BaseModel):
    """Betting game model."""
    id: str = Field(..., description="Game ID")
    home_team: str = Field(..., description="Home team name")
    away_team: str = Field(..., description="Away team name")
    spread: float = Field(..., description="Point spread")
    home_odds: int = Field(..., description="Home team odds")
    away_odds: int = Field(..., description="Away team odds")
    game_date: datetime = Field(..., description="Game date and time")
    sport: str = Field(..., description="Sport type")
    league: str = Field(..., description="League name")


class BettingAnalysis(BaseModel):
    """Betting analysis model."""
    game_id: str = Field(..., description="Game ID")
    recommended_pick: str = Field(..., description="Recommended team to bet on")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence level (0-1)")
    reasoning: str = Field(..., description="Analysis reasoning")
    risk_level: str = Field(..., description="Risk level (low/medium/high)")


class User(BaseModel):
    """User model."""
    id: str = Field(..., description="User ID")
    username: str = Field(..., description="Username")
    email: str = Field(..., description="Email address")
    is_active: bool = Field(default=True, description="User active status")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Account creation date")


class Token(BaseModel):
    """Token response model."""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    refresh_token: Optional[str] = Field(None, description="Refresh token")
    expires_in: Optional[int] = Field(None, description="Token expiration time in seconds")


class TokenData(BaseModel):
    """Token data model."""
    username: Optional[str] = None


# Authentication Schemas
class UserSignUp(BaseModel):
    """User signup request model."""
    email: str = Field(..., description="User email address")
    password: str = Field(..., min_length=8, description="User password (min 8 characters)")
    username: Optional[str] = Field(None, description="Username (optional, defaults to email prefix)")


class UserLogin(BaseModel):
    """User login request model."""
    email: str = Field(..., description="User email address")
    password: str = Field(..., description="User password")


class PasswordResetRequest(BaseModel):
    """Password reset request model."""
    email: str = Field(..., description="User email address")


class PasswordReset(BaseModel):
    """Password reset model."""
    token: str = Field(..., description="Password reset token")
    password: str = Field(..., min_length=8, description="New password (min 8 characters)")


class AuthResponse(BaseModel):
    """Authentication response model."""
    user: User = Field(..., description="User information")
    session: Token = Field(..., description="Session tokens")


class MessageResponse(BaseModel):
    """Generic message response model."""
    message: str = Field(..., description="Response message")
    success: bool = Field(default=True, description="Operation success status")
