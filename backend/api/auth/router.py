from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Optional
import uuid
import hashlib
import secrets

from database import get_session
from models.user import User
from schemas.user import UserCreate, UserLogin, UserResponse
from core.auth import get_current_user_id

auth_router = APIRouter()

def hash_password(password: str) -> str:
    """Hash a password with salt"""
    salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return f"{salt}:{hashed.hex()}"

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    salt, stored_hash = hashed_password.split(':')
    new_hash = hashlib.pbkdf2_hmac('sha256', plain_password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return new_hash.hex() == stored_hash

@auth_router.post("/sign-up/email", response_model=UserResponse)
def register(user_data: UserCreate, session: Session = Depends(get_session)):
    # Check if user already exists
    existing_user = session.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create new user
    user_id = str(uuid.uuid4())
    hashed_password = hash_password(user_data.password)

    db_user = User(
        id=user_id,
        email=user_data.email,
        name=user_data.name,
        password_hash=hashed_password
    )

    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    return UserResponse.model_validate(db_user)

@auth_router.post("/login")
def login(user_data: UserLogin, session: Session = Depends(get_session)):
    # Find user by email
    user = session.query(User).filter(User.email == user_data.email).first()
    if not user or not verify_password(user_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    # Since we're using Better Auth for JWT, we return a message indicating that
    # authentication should be handled by the frontend with Better Auth
    return {
        "message": "Please use Better Auth for login",
        "detail": "Backend relies on Better Auth JWT tokens",
        "user_id": user.id
    }

@auth_router.post("/logout")
def logout():
    # Since we're using Better Auth, logout is handled on the frontend
    return {"message": "Please use Better Auth for logout"}

@auth_router.get("/me", response_model=UserResponse)
def get_current_user(
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    # Retrieve user from database using the ID extracted from JWT
    user = session.get(User, current_user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse.model_validate(user)