import importlib
import pkgutil

import databases
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, declared_attr

from app.core.config import settings

dsn = settings.platform_dsn
database = databases.Database(dsn)
engine = create_async_engine(dsn)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)


class BaseModel(AsyncAttrs, DeclarativeBase):
    __abstract__ = True

    @declared_attr.directive
    def __tablename__(cls) -> str:
        return f"{cls.__name__.lower()}s"


def import_all_models() -> None:
    from app import modules

    for _finder, name, _is_pkg in pkgutil.iter_modules(modules.__path__, prefix="app.modules."):
        try:
            importlib.import_module(f"{name}.models")
        except ModuleNotFoundError:
            continue
