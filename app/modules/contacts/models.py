import uuid

from sqlalchemy import ForeignKey, Index, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.common.models import CreatedAtMixin, UpdatedAtMixin, UuidPkMixin
from app.core.databases import BaseModel
from app.modules.users.models import User


class Contact(UuidPkMixin, CreatedAtMixin, UpdatedAtMixin, BaseModel):
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="cascade"))
    user: Mapped[User] = relationship("User", back_populates="contacts")

    source: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=True)
    phone: Mapped[str] = mapped_column(String(50), nullable=True)
    photo: Mapped[str] = mapped_column(String(500), nullable=True)
    keywords: Mapped[str] = mapped_column(String, nullable=True)

    __table_args__ = (
        UniqueConstraint("user_id", "email", name="idx_contacts_user_email_unique"),
        Index(
            "idx_contacts_keywords_trgm",
            "keywords",
            postgresql_using="gin",
            postgresql_ops={"keywords": "gin_trgm_ops"},
        ),
    )
