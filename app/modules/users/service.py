import uuid
from typing import Optional

from fastapi import Depends, Request
from fastapi.security import HTTPBearer as BaseHTTPBearer
from fastapi_users import BaseUserManager, FastAPIUsers, UUIDIDMixin, models
from fastapi_users.authentication import (
    AuthenticationBackend,
    BearerTransport,
    JWTStrategy,
)
from fastapi_users_db_sqlalchemy import SQLAlchemyUserDatabase
from httpx_oauth.clients.google import GoogleOAuth2, GoogleOAuth2AuthorizeParams
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.databases import async_session_maker
from app.modules.users.models import OAuthAccount, User


async def get_async_session() -> AsyncSession:
    return async_session_maker()


async def get_user_db(session: AsyncSession = Depends(get_async_session)):
    yield SQLAlchemyUserDatabase(session, User, OAuthAccount)


class GoogleOAuth2WithRefreshToken(GoogleOAuth2):
    async def get_authorization_url(self, *args, extras_params: GoogleOAuth2AuthorizeParams | None = None, **kwargs):
        if not extras_params:
            extras_params = GoogleOAuth2AuthorizeParams(access_type="offline", prompt="consent")
        return await super().get_authorization_url(*args, extras_params=extras_params, **kwargs)


google_oauth_client = GoogleOAuth2WithRefreshToken(
    settings.google_client_id,
    settings.google_client_secret,
    scopes=[
        "email",
        "profile",
        "https://www.googleapis.com/auth/calendar",
        "https://www.googleapis.com/auth/contacts",
        "https://www.googleapis.com/auth/drive.file",
        "https://www.googleapis.com/auth/directory.readonly",
        "https://www.googleapis.com/auth/admin.directory.user.readonly",
        "https://www.googleapis.com/auth/admin.directory.group.readonly",
        "https://www.googleapis.com/auth/admin.directory.group.member.readonly",
        "https://www.googleapis.com/auth/admin.directory.resource.calendar.readonly",
    ],
)


class UserManager(UUIDIDMixin, BaseUserManager[User, uuid.UUID]):
    reset_password_token_secret = settings.jwt_secret
    verification_token_secret = settings.jwt_secret

    async def on_after_register(self, user: User, request: Optional[Request] = None):
        print(f"User {user.id} has registered.")

    async def on_after_forgot_password(self, user: User, token: str, request: Optional[Request] = None):
        print(f"User {user.id} has forgot their password. Reset token: {token}")

    async def on_after_request_verify(self, user: User, token: str, request: Optional[Request] = None):
        print(f"Verification requested for user {user.id}. Verification token: {token}")


async def get_user_manager(user_db: SQLAlchemyUserDatabase = Depends(get_user_db)):
    yield UserManager(user_db)


class HTTPBearer(BaseHTTPBearer):
    async def __call__(self, request: Request) -> str | None:
        creds = await super().__call__(request)
        if creds is None:
            return None
        return creds.credentials


class BearerTokenTransport(BearerTransport):
    scheme = HTTPBearer(auto_error=False)

    def __init__(self) -> None:
        pass


bearer_transport = BearerTokenTransport()


def get_jwt_strategy() -> JWTStrategy[models.UP, models.ID]:
    return JWTStrategy(secret=settings.jwt_secret, lifetime_seconds=settings.jwt_lifetime)


auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)

fastapi_users = FastAPIUsers[User, uuid.UUID](get_user_manager, [auth_backend])

current_active_user = fastapi_users.current_user(active=True)
