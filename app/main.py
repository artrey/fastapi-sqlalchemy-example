import logging.config
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text
from starlette.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.databases import database
from app.modules.routes import router as main_router

log_level_upper = settings.log_level.upper()

log_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {
            "format": "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": log_level_upper,
            "formatter": "default",
            "stream": "ext://sys.stdout",
        },
    },
    "loggers": {
        "app": {"handlers": ["console"], "level": log_level_upper, "propagate": False},
        "watchfiles": {"level": "WARNING", "propagate": True},
        "httpcore": {"level": "WARNING", "propagate": True},
    },
    "root": {"handlers": ["console"], "level": log_level_upper},
}

logging.config.dictConfig(log_config)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.debug("🚀 Starting application lifespan...")
    await database.connect()
    logger.debug("✅ Application lifespan started successfully")

    yield

    logger.debug("🔄 Shutting down application...")
    await database.disconnect()
    logger.debug("✅ Application lifespan ended successfully")


app = FastAPI(
    title="Supaplan Mobile API",
    description="FastAPI backend for Supaplan platform",
    version="1.0.0",
    lifespan=lifespan,
    redirect_slashes=False,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(main_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
async def root() -> dict:
    logger.debug("🌐 Root endpoint accessed")
    return {"message": "Supaplan API is running"}


@app.get("/health", include_in_schema=False)
async def health_check() -> dict:
    from app.core.databases import async_session_maker

    async with async_session_maker() as session:
        await session.execute(text("SELECT 1"))
    return {"database": "healthy"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True, log_level=settings.log_level.lower())
