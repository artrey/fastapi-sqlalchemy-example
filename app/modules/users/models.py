import typing as ty
import uuid

from fastapi_users_db_sqlalchemy import SQLAlchemyBaseOAuthAccountTable, SQLAlchemyBaseUserTable
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.common.models import UuidPkMixin
from app.core.databases import BaseModel

if ty.TYPE_CHECKING:
    from app.modules.contacts.models import Contact


class User(UuidPkMixin, SQLAlchemyBaseUserTable[uuid.UUID], BaseModel):
    __tablename__ = "users"

    oauth_accounts: Mapped[list["OAuthAccount"]] = relationship(
        "OAuthAccount",
        lazy="joined",
        back_populates="user",
        cascade="delete, merge, delete-orphan",
    )
    contacts: Mapped[list["Contact"]] = relationship("Contact", back_populates="user")


class OAuthAccount(UuidPkMixin, SQLAlchemyBaseOAuthAccountTable[uuid.UUID], BaseModel):
    __tablename__ = "oauth_accounts"

    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="cascade"))
    user: Mapped[User] = relationship("User", back_populates="oauth_accounts")
