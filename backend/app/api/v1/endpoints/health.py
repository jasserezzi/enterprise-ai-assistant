from fastapi import APIRouter, HTTPException
from sqlalchemy import text

from app.database.session import engine

router = APIRouter()


@router.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "service": "enterprise-ai-assistant",
    }


@router.get("/health/database", tags=["Health"])
async def database_health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed",
        )