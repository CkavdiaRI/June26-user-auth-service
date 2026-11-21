from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.core.security import get_auth_service, get_current_user
from app.db.models import User
from app.schemas.auth import Credentials, TokenOut, UserOut
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=UserOut, status_code=201, summary="Create an account")
async def signup(data: Credentials, service: AuthService = Depends(get_auth_service)):
    return await service.signup(data)


@router.post("/login", response_model=TokenOut, summary="Log in and get a token")
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    service: AuthService = Depends(get_auth_service),
):
    token = await service.login(form.username, form.password)
    return {"access_token": token}


@router.get("/validate-token", response_model=UserOut, summary="Is this token good? Who is it?")
async def validate_token(user: User = Depends(get_current_user)):
    return user
