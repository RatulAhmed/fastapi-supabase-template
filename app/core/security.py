from typing import Optional, Dict, Any
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import jwt
from jwt import PyJWTError

from app.core.config import settings
from app.core.logging import get_logger
from app.core.supabase import get_supabase_client

logger = get_logger(__name__)

# Security scheme
security = HTTPBearer()

class SupabaseAuth:
    """Supabase authentication utilities."""
    
    @staticmethod
    def verify_jwt(token: str) -> Dict[str, Any]:
        """Verify Supabase JWT token."""
        try:
            # Decode token without verification first to get the header
            unverified_header = jwt.get_unverified_header(token)
            
            # Get the key ID from the header
            kid = unverified_header.get('kid')
            if not kid:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token header"
                )
            
            # Get Supabase public key (you'll need to fetch this from Supabase)
            # For now, we'll use a simplified approach
            payload = jwt.decode(
                token,
                options={"verify_signature": False}  # In production, verify with Supabase public key
            )
            
            return payload
            
        except PyJWTError as e:
            logger.error(f"JWT verification failed: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )
    
    @staticmethod
    async def get_user_from_token(token: str) -> Dict[str, Any]:
        """Get user information from Supabase JWT token."""
        payload = SupabaseAuth.verify_jwt(token)
        
        # Extract user information from Supabase JWT payload
        user_id = payload.get('sub')
        email = payload.get('email')
        
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )
        
        return {
            "id": user_id,
            "email": email,
            "role": payload.get('role', 'authenticated'),
            "aud": payload.get('aud', 'authenticated')
        }

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
    """Get current user from Supabase JWT token."""
    token = credentials.credentials
    return await SupabaseAuth.get_user_from_token(token)
