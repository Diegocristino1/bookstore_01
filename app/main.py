from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI

from app.auth.router import router as auth_router
from app.config import get_settings
from app.database import Base, engine
from app.routers.health import router as health_router
from app.routers.product import router as product_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    if settings.auto_create_tables:
        try:
            Base.metadata.create_all(bind=engine)
        except Exception:
            # In serverless deployments, schema management should run outside app startup.
            logger.exception("Automatic table creation failed during startup")
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(title=settings.app_name, lifespan=lifespan)
    app.include_router(health_router)
    app.include_router(auth_router)
    app.include_router(product_router)
    return app


app = create_app()
