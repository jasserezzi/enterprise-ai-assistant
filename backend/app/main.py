
import logging

from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import (
    AppException,
    app_exception_handler,
)
from app.core.logging import setup_logging
from app.api.v1.router import api_router


setup_logging()

logger = logging.getLogger(__name__)


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "An enterprise AI assistant with "
        "RAG and controlled tool execution."
    ),
)

app.add_exception_handler(
    AppException,
    app_exception_handler,
)

app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/")
async def root():
    return {
        "message": "Enterprise AI Assistant API is running",
        "version": settings.app_version,
    }

logger.info("Enterprise AI Assistant application initialized")