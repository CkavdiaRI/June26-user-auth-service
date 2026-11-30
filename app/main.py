from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware

from app.core.errors import AppError
from app.core.handlers import handle_app_error
from app.routers import auth, users
from app.core.config import settings
from app.core.security import jwt_service


app = FastAPI(title="ShopNest User Authentication Service")
app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.add_exception_handler(AppError, handle_app_error)


app.add_middleware(SessionMiddleware, secret_key=settings.session_secret)

@app.get("/.well-known/jwks.json", summary="Our public key. Any service can read it and check our tokens.")
async def jwks():
    return {"keys": [jwt_service.public_jwk()]}