from fastapi import APIRouter
from helpers.ai_info import get_formatted_ai_info

router = APIRouter()


@router.get("/info")
async def get_info():
    return {
        "message": "This is a FastAPI application with a modular structure, including endpoints, services, and database interactions."
    }


@router.get("/info-ai")
async def get_info_ai():
    """Get formatted AI runtime environment information."""
    return get_formatted_ai_info()
