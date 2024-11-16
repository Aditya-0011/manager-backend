from fastapi import APIRouter, Depends

from controllers.portfolio import PortfolioController
from schemas.portfolio import Message_Schema, Project_Schema, Project_Create_Schema, Project_Update_Schema, Technology_Schema, Technology_Create_Schema, Technology_Update_Schema
from utils.auth import auth_user

router = APIRouter()
controller = PortfolioController()

"""
Routes to read and delete messages
"""


@router.get("/messages", response_model=list[Message_Schema], summary="Get all messages")
async def get_messages(isAuth = Depends(auth_user)):
    return await controller.get_messages()


@router.delete("/messages/{message_id}", response_model=str, summary="Deletes a message")
async def delete_message(message_id: str, isAuth = Depends(auth_user)):
    return await controller.delete_messages(message_id)


"""
Routes to perform CRUD operations on projects collection
"""


@router.get("/projects", response_model=list[Project_Schema], summary="Get all projects")
async def get_projects(isAuth = Depends(auth_user)):
    return await controller.get_projects()


@router.post("/create_project", response_model=str, summary="Creates a project")
async def create_project(data: Project_Create_Schema, isAuth = Depends(auth_user)):
    return await controller.create_project(data)


@router.post("/update_project", response_model=str, summary="Updates a project")
async def update_project(data: Project_Update_Schema, isAuth = Depends(auth_user)):
    return await controller.update_project(data)

@router.delete("/delete_project/{project_id}", response_model=str, summary="Deletes a project")
async def delete_project(project_id: str, isAuth = Depends(auth_user)):
    return await controller.delete_project(project_id)


"""
Routes to perform CRUD operations on projects collection
"""


@router.get("/technologies", response_model=list[Technology_Schema], summary="Get all technologies")
async def get_technologies(isAuth = Depends(auth_user)):
    return await controller.get_technologies()

@router.post("/create_technology", response_model=str, summary="Creates a technology")
async def create_technology(data: Technology_Create_Schema, isAuth = Depends(auth_user)):
    return await controller.create_technology(data)

@router.post("/update_technology", response_model=str, summary="Updates a technology")
async def update_technology(data: Technology_Update_Schema, isAuth = Depends(auth_user)):
    return await controller.update_technology(data)

@router.delete("/delete_technology/{technology_id}", response_model=str, summary="Deletes a technology")
async def delete_technology(technology_id: str, isAuth = Depends(auth_user)):
    return await controller.delete_technology(technology_id)