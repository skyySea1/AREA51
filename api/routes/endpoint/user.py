from fastapi import APIRouter, HTTPException

from helpers.db_config import DatabaseSession
from data.models import User, UserRequest, UserResponse
from services import user_service

router = APIRouter()


@router.post("/create/", response_model=UserResponse, status_code=201)
async def create_user(request: UserRequest, db: DatabaseSession):
    obj = User(**request.model_dump())

    id = await user_service.create_user(obj, db)
    if id is None:
        raise HTTPException(status_code=400, detail="Failed to create User")

    obj = await user_service.find_by_id(id, db)
    if obj is None:
        raise HTTPException(status_code=404, detail="User not found after creation")

    return UserResponse(message="created", model=obj)


@router.get("/", response_model=UserResponse)
async def get_user(id: int, db: DatabaseSession):
    obj = await user_service.find_by_id(id, db)

    if obj is None:
        raise HTTPException(status_code=404, detail="User not found")

    return UserResponse(message="found", model=obj)
