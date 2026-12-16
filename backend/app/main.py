from fastapi import FastAPI

from app.core.config import settings
from app.api.v1.router import api_router


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "An enterprise AI assistant with "
        "RAG and controlled tool execution."
    ),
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