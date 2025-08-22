from fastapi import APIRouter

from app.core.config import settings
from app.modules.users.schemas import UserRead, UserUpdate
from app.modules.users.service import auth_backend, fastapi_users, google_oauth_client

router = APIRouter()

router.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"],
)
router.include_router(
    fastapi_users.get_oauth_router(google_oauth_client, auth_backend, settings.jwt_secret),
    prefix="/auth/google",
    tags=["auth"],
)
