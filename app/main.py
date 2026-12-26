from fastapi import FastAPI

from app.api.routes import ask, health
from app.core.config import get_settings


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )
    application.include_router(health.router)
    application.include_router(ask.router)
    return application


app = create_app()
