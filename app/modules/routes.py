import importlib
import logging
import pkgutil
import typing as ty

from fastapi import APIRouter

import app.common.crud_router_patch  # noqa: F401

logger = logging.getLogger(__name__)


def find_all_routers() -> ty.Iterable[APIRouter]:
    from app import modules

    for _finder, name, _is_pkg in pkgutil.iter_modules(modules.__path__, prefix="app.modules."):
        try:
            module_routes = importlib.import_module(f"{name}.routes")
            module_router = getattr(module_routes, "router", None)
            if module_router is None:
                logger.warning(f"module {name=} has no router!")
                continue
            yield module_router
        except ModuleNotFoundError:
            continue


router = APIRouter()

for module_router in find_all_routers():
    router.include_router(module_router)
