from fastapi import Depends, FastAPI

from helpers.authentication import authenticate
from routes.endpoint.user import router as router_user
from routes.info import router as router_info


def setup(app: FastAPI):
    """Register all API routers in the application instance."""

    app.include_router(
        router_user,
        prefix="/api/user",
        tags=["user"],
        dependencies=[Depends(authenticate)],
    )
    app.include_router(router_info, prefix="/api/info", tags=["info"])
