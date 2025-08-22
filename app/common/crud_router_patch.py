import typing as ty

import fastapi_crudrouter
from pydantic import BaseModel, create_model


def get_pk_type_patch(schema: ty.Type[BaseModel], pk_field: str) -> ty.Any:
    try:
        return schema.model_fields[pk_field].annotation
    except KeyError:
        return int


def schema_factory_patch[T](schema_cls: ty.Type[T], pk_field_name: str = "id", name: str = "Create") -> ty.Type[T]:
    fields = {name: (f.annotation, f.default) for name, f in schema_cls.model_fields.items()}
    name = schema_cls.__name__ + name
    return create_model(name, **fields)


fastapi_crudrouter.core.databases.get_pk_type = get_pk_type_patch
fastapi_crudrouter.core._utils.get_pk_type = get_pk_type_patch
fastapi_crudrouter.core._utils.schema_factory = schema_factory_patch
fastapi_crudrouter.core._base.schema_factory = schema_factory_patch
