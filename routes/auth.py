from fastapi import APIRouter

from controllers.auth import AuthController
from schemas.auth import LoginSchema

router = APIRouter()
controller = AuthController()

"""
Routes to login admin and verify token
"""


@router.post("/login", response_model=dict[str, str], summary="Login admin")
async def login(data: LoginSchema):
    return await controller.login(data)
