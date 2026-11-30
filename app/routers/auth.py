from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from authlib.integrations.base_client import OAuthError
from fastapi import APIRouter, Depends, Request
from joserfc.errors import JoseError

from app.core.security import get_auth_service, get_current_user, get_social_login_service
from app.db.models import User
from app.schemas.auth import Credentials, TokenOut, UserOut
from app.services.auth_service import AuthService
from app.core.errors import LoginFailedError
from app.core.oauth import oauth
from app.services.social_login_service import SocialLoginService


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


@router.get("/login/google", summary="Continue with Google")
async def login_with_google(
    request: Request,
    social: SocialLoginService = Depends(get_social_login_service),
    service: AuthService = Depends(get_auth_service)
    ):

    return await oauth.google.authorize_redirect(
        request,
        request.url_for("google_callback")
    )

@router.get("/google/callback", repsonse_model=TokenOut, include_in_schema=False)
async def google_callback(
    request: Request,
    social: SocialLoginService = Depends(get_social_login_service),
    service: AuthService = Depends(get_auth_service)
    ):

    try:
        token = await oauth.google.authorize_access_token(request)

    except (OAuthError, JoseError) as error:
        raise LoginFailedError(
            f"Google login failed: {error.error}"
        )

    person = token["userinfo"]

    user = await social.find_or_create("google", person["sub"])

    return {
        "access_token": service.jwt_service.create_token(user)
    }