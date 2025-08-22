import uuid

from pydantic import BaseModel


class ContactUpdateShema(BaseModel):
    source: str
    email: str
    name: str | None = None
    phone: str | None = None
    photo: str | None = None


class ContactShema(ContactUpdateShema):
    id: uuid.UUID


class ContactCreateShema(ContactUpdateShema):
    id: uuid.UUID | None = None
