from typing import Any

from fastapi import Depends, HTTPException
from fastapi_crudrouter import DatabasesCRUDRouter
from fastapi_crudrouter.core import NOT_FOUND
from fastapi_crudrouter.core.databases import CALLABLE

from app.core.databases import database
from app.modules.contacts.models import Contact
from app.modules.contacts.schemas import ContactCreateShema, ContactShema, ContactUpdateShema
from app.modules.contacts.service import prepare_keywords
from app.modules.users.models import User
from app.modules.users.service import current_active_user


class ContactCRUDRouter(DatabasesCRUDRouter):
    def _create(self, *args: Any, **kwargs: Any) -> CALLABLE:
        async def route(
            schema: self.create_schema,  # type: ignore
            user: User = Depends(current_active_user),
        ) -> ContactShema:
            query = self.table.insert()

            try:
                rid = await self.db.execute(
                    query=query,
                    values=schema.model_dump(exclude_none=True)
                    | {
                        "user_id": user.id,
                        "keywords": prepare_keywords(schema.email, schema.name),
                    },
                )
                if rid != getattr(schema, self._pk, rid):
                    setattr(schema, self._pk, rid)

                return schema
            except Exception:
                raise HTTPException(422, "Key already exists") from None

        return route

    def _update(self, *args: Any, **kwargs: Any) -> CALLABLE:
        async def route(
            item_id: self._pk_type,  # type: ignore
            schema: self.update_schema,  # type: ignore
            user: User = Depends(current_active_user),
        ) -> ContactShema:
            query = self.table.update().where(self._pk_col == item_id, Contact.user_id == user.id)

            try:
                await self.db.fetch_one(
                    query=query,
                    values=schema.dict(exclude={self._pk})
                    | {
                        "keywords": prepare_keywords(schema.email, schema.name),
                    },
                )
                return await self._get_one()(item_id)
            except Exception as e:
                raise NOT_FOUND from e

        return route


router = ContactCRUDRouter(
    schema=ContactShema,
    create_schema=ContactCreateShema,
    update_schema=ContactUpdateShema,
    table=Contact.__table__,
    database=database,
    dependencies=[Depends(current_active_user)],
    tags=["contacts"],
)
