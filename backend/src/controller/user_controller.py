from fastapi import APIRouter, Depends, HTTPException
from ..service.user_service import UserService
from ..system.dependencies import get_user_service
from .models import RegisterRequest, LoginRequest, TokenResponse, UserResponse

router = APIRouter(prefix="/api", tags=["auth"])

@router.post("/register", response_model=UserResponse)
def register(data: RegisterRequest, service: UserService = Depends(get_user_service)):
    user = service.create_user(data.username, data.password)
    return user.to_json()

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, service: UserService = Depends(get_user_service)):
    token = service.login(data.username, data.password)
    if not token:
        raise HTTPException(401, "Invalid username or password")

    return TokenResponse(access_token=token, token_type="bearer")
