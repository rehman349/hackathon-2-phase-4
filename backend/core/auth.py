from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Optional
from datetime import datetime
from .config import settings
from sqlmodel import Session
from database import get_session
from models.user import User

security = HTTPBearer()

def verify_token(token: str) -> dict:
    """
    Verify JWT token issued by Better Auth and extract user info.

    Args:
        token: JWT token string

    Returns:
        Dictionary containing user information from the token

    Raises:
        HTTPException: If token is invalid or expired
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Decode the JWT token using the same secret as Better Auth
        payload = jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=[settings.ALGORITHM]
        )

        # Extract user_id from the token
        user_id: str = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        return payload

    except JWTError:
        raise credentials_exception

def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> str:
    """
    Dependency to get the current user ID from the JWT token.

    Args:
        credentials: HTTP authorization credentials from the request
        session: Database session

    Returns:
        User ID extracted from the JWT token

    Raises:
        HTTPException: If token is invalid or user doesn't exist
    """
    token = credentials.credentials

    # Verify the token and get payload
    payload = verify_token(token)
    user_id = payload.get("sub")

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

    # Optionally verify user still exists in DB (can be skipped for performance)
    # user = session.get(User, user_id)
    # if not user:
    #     raise HTTPException(
    #         status_code=status.HTTP_401_UNAUTHORIZED,
    #         detail="User not found"
    #     )

    return user_id