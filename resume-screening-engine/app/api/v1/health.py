from fastapi import APIRouter
from app.core.config import settings

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("")
def health_check():
    return {
        "status": "ok",
        "environment": getattr(settings, "ENVIRONMENT", "unknown"),
        "gemini_configured": bool(getattr(settings, "GEMINI_API_KEY", None))
    }
