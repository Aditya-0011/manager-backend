from fastapi import APIRouter

from controllers.auth import AuthController
from schemas.auth import LoginSchema
from utils.auth import verify_token

router = APIRouter()
controller = AuthController()

"""
Routes to login admin and verify token
"""


@router.post("/login", response_model=dict[str, str], summary="Login admin")
async def login(data: LoginSchema):
    return await controller.login(data)


@router.get("/verify/{token}", response_model=str, summary="Verify token")
async def verify(token: str):
    return await verify_token(token)
