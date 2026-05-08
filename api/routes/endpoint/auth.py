from fastapi import APIRouter
from data.schemas import LoginRequest

router = APIRouter()


# todo implement login endpoint, returning a JWT token on successful authentication
@router.post("/login/", response_model=LoginRequest)
async def login(request: LoginRequest):
    pass
