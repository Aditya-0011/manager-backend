from fastapi import APIRouter, Depends

from controllers.portfolio import PortfolioController
from schemas.portfolio import (
    MessageSchema,
    ProjectSchema,
    ProjectCreateSchema,
    ProjectUpdateSchema,
    TechnologySchema,
    TechnologyCreateSchema,
    TechnologyUpdateSchema,
    ExperienceCreateSchema,
    ExperienceUpdateSchema,
    ExperienceSchema,
)
from utils.auth import auth_user

router = APIRouter()
controller = PortfolioController()


@router.get("/messages", response_model=list[MessageSchema], summary="Get all messages")
async def get_messages(_=Depends(auth_user)):
    return await controller.get_messages()


@router.delete("/message/{message_id}", response_model=str, summary="Deletes a message")
async def delete_message(message_id: str, _=Depends(auth_user)):
    return await controller.delete_messages(message_id)


@router.get("/projects", response_model=list[ProjectSchema], summary="Get all projects")
async def get_projects(_=Depends(auth_user)):
    return await controller.get_projects()


@router.post("/project/create", response_model=str, summary="Creates a project")
async def create_project(data: ProjectCreateSchema, _=Depends(auth_user)):
    return await controller.create_project(data)


@router.post("/project/update", response_model=str, summary="Updates a project")
async def update_project(data: ProjectUpdateSchema, _=Depends(auth_user)):
    return await controller.update_project(data)


@router.delete("/project/{project_id}", response_model=str, summary="Deletes a project")
async def delete_project(project_id: str, _=Depends(auth_user)):
    return await controller.delete_project(project_id)


@router.get(
    "/technologies",
    response_model=list[TechnologySchema],
    summary="Get all technologies",
)
async def get_technologies(_=Depends(auth_user)):
    return await controller.get_technologies()


@router.post("/technology/create", response_model=str, summary="Creates a technology")
async def create_technology(data: TechnologyCreateSchema, _=Depends(auth_user)):
    return await controller.create_technology(data)


@router.post("/technology/update", response_model=str, summary="Updates a technology")
async def update_technology(data: TechnologyUpdateSchema, _=Depends(auth_user)):
    return await controller.update_technology(data)


@router.delete(
    "/technology/{technology_id}", response_model=str, summary="Deletes a technology"
)
async def delete_technology(technology_id: str, _=Depends(auth_user)):
    return await controller.delete_technology(technology_id)


@router.get(
    "/experiences",
    response_model=list[ExperienceSchema],
    summary="Get all experiences",
)
async def get_experiences(_=Depends(auth_user)):
    return await controller.get_experiences()


@router.post("/experience/create", response_model=str, summary="Creates an experience")
async def create_experience(data: ExperienceCreateSchema, _=Depends(auth_user)):
    return await controller.create_experience(data)


@router.post("/experience/update", response_model=str, summary="Updates an experience")
async def update_experience(data: ExperienceUpdateSchema, _=Depends(auth_user)):
    return await controller.update_experience(data)


@router.delete(
    "/experience/{experiences_id}", response_model=str, summary="Deletes an experience"
)
async def delete_experience(experiences_id: str, _=Depends(auth_user)):
    return await controller.delete_experience(experiences_id)
