from fastapi import APIRouter, HTTPException, status, Depends
from app.core.supabase import get_supabase_client
from app.core.security import get_current_user
from app.models.schemas import (
    User, UserSignUp, UserLogin, PasswordResetRequest, 
    PasswordReset, AuthResponse, MessageResponse
)
from app.core.logging import get_logger

logger = get_logger(__name__)
router = APIRouter()


@router.post("/signup", response_model=AuthResponse, tags=["auth"])
async def signup(user_data: UserSignUp):
    """Create a new user account."""
    try:
        supabase = get_supabase_client()
        
        # Create user in Supabase
        response = supabase.auth.sign_up({
            "email": user_data.email,
            "password": user_data.password,
            "options": {
                "data": {
                    "username": user_data.username or user_data.email.split('@')[0]
                }
            }
        })
        
        if response.user:
            logger.info(f"New user signed up: {user_data.email}")
            
            # Create user object
            user = User(
                id=response.user.id,
                username=user_data.username or user_data.email.split('@')[0],
                email=user_data.email,
                is_active=response.user.email_confirmed_at is not None,
                created_at=response.user.created_at
            )
            
            # Create session object
            session = response.session
            token_data = {
                "access_token": session.access_token,
                "token_type": "bearer",
                "refresh_token": session.refresh_token,
                "expires_in": session.expires_in
            }
            
            return AuthResponse(user=user, session=token_data)
        else:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Failed to create user account"
            )
            
    except Exception as e:
        logger.error(f"Signup error for {user_data.email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create user account"
        )


@router.post("/login", response_model=AuthResponse, tags=["auth"])
async def login(user_data: UserLogin):
    """Authenticate user and return session."""
    try:
        supabase = get_supabase_client()
        
        # Sign in user
        response = supabase.auth.sign_in_with_password({
            "email": user_data.email,
            "password": user_data.password
        })
        
        if response.user and response.session:
            logger.info(f"User logged in: {user_data.email}")
            
            # Create user object
            user = User(
                id=response.user.id,
                username=response.user.user_metadata.get('username', user_data.email.split('@')[0]),
                email=user_data.email,
                is_active=response.user.email_confirmed_at is not None,
                created_at=response.user.created_at
            )
            
            # Create session object
            session = response.session
            token_data = {
                "access_token": session.access_token,
                "token_type": "bearer",
                "refresh_token": session.refresh_token,
                "expires_in": session.expires_in
            }
            
            return AuthResponse(user=user, session=token_data)
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
            
    except Exception as e:
        logger.error(f"Login error for {user_data.email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )


@router.post("/logout", response_model=MessageResponse, tags=["auth"])
async def logout(current_user: dict = Depends(get_current_user)):
    """Logout user and invalidate session."""
    try:
        supabase = get_supabase_client()
        
        # Sign out user
        supabase.auth.sign_out()
        
        logger.info(f"User logged out: {current_user.get('email')}")
        
        return MessageResponse(
            message="Successfully logged out",
            success=True
        )
        
    except Exception as e:
        logger.error(f"Logout error for {current_user.get('email')}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to logout"
        )


@router.post("/refresh", response_model=AuthResponse, tags=["auth"])
async def refresh_token(refresh_token: str):
    """Refresh access token using refresh token."""
    try:
        supabase = get_supabase_client()
        
        # Refresh session
        response = supabase.auth.refresh_session(refresh_token)
        
        if response.user and response.session:
            logger.info(f"Token refreshed for user: {response.user.email}")
            
            # Create user object
            user = User(
                id=response.user.id,
                username=response.user.user_metadata.get('username', response.user.email.split('@')[0]),
                email=response.user.email,
                is_active=response.user.email_confirmed_at is not None,
                created_at=response.user.created_at
            )
            
            # Create session object
            session = response.session
            token_data = {
                "access_token": session.access_token,
                "token_type": "bearer",
                "refresh_token": session.refresh_token,
                "expires_in": session.expires_in
            }
            
            return AuthResponse(user=user, session=token_data)
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
            
    except Exception as e:
        logger.error(f"Token refresh error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )


@router.post("/forgot-password", response_model=MessageResponse, tags=["auth"])
async def forgot_password(reset_data: PasswordResetRequest):
    """Send password reset email."""
    try:
        supabase = get_supabase_client()
        
        # Send password reset email
        response = supabase.auth.reset_password_email(reset_data.email)
        
        logger.info(f"Password reset email sent to: {reset_data.email}")
        
        return MessageResponse(
            message="Password reset email sent successfully",
            success=True
        )
        
    except Exception as e:
        logger.error(f"Password reset error for {reset_data.email}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to send password reset email"
        )


@router.post("/reset-password", response_model=MessageResponse, tags=["auth"])
async def reset_password(reset_data: PasswordReset):
    """Reset password using token."""
    try:
        supabase = get_supabase_client()
        
        # Update password
        response = supabase.auth.update_user({
            "password": reset_data.password
        })
        
        logger.info("Password reset successful")
        
        return MessageResponse(
            message="Password reset successfully",
            success=True
        )
        
    except Exception as e:
        logger.error(f"Password reset error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to reset password"
        )


@router.get("/me", response_model=User, tags=["auth"])
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """Get current user information."""
    logger.info(f"User info requested for user: {current_user.get('id')}")
    
    return User(
        id=current_user.get('id'),
        username=current_user.get('email', '').split('@')[0],  # Use email prefix as username
        email=current_user.get('email', ''),
        is_active=True,
        created_at=None  # You can fetch this from Supabase if needed
    )
