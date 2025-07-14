from asyncio import gather
from fastapi import HTTPException
from bson import ObjectId

from configs.mongo import MongoClient
from schemas.portfolio import (
    MessageSchema,
    ProjectSchema,
    ProjectCreateSchema,
    ProjectUpdateSchema,
    TechnologySchema,
    TechnologyCreateSchema,
    TechnologyUpdateSchema,
    ExperienceCreateSchema,
    ExperienceSchema,
    ExperienceUpdateSchema,
)


class PortfolioController:
    def __init__(self):
        self.mongo = MongoClient()

    # Controllers to read and delete messages

    async def get_messages(self) -> list[MessageSchema]:
        try:
            messages_collection = self.mongo.get_collection("messages")
            if not (
                messages := await messages_collection.find({}).to_list(length=None)
            ):
                raise HTTPException(status_code=404, detail="No messages found")
            for message in messages:
                message["_id"] = str(message["_id"])

            return messages
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while fetching messages: {e}",
            ) from e

    async def delete_messages(self, message_id: str) -> str:
        try:
            _id = ObjectId(message_id)
            messages_collection = self.mongo.get_collection("messages")
            await messages_collection.delete_one({"_id": _id})
            return "Message deleted"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while deleting message: {e}",
            ) from e

    # Controllers to perform CRUD operations on projects collection

    async def get_projects(self) -> list[ProjectSchema]:
        try:
            projects_collection = self.mongo.get_collection("projects")
            if not (
                projects := await projects_collection.find({}).to_list(length=None)
            ):
                raise HTTPException(status_code=404, detail="No projects found")
            for project in projects:
                project["_id"] = str(project["_id"])
                project["technologies"] = [str(i) for i in project["technologies"]]
            return projects
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while fetching projects: {e}",
            ) from e

    async def create_project(self, data: ProjectCreateSchema) -> str:
        try:
            projects_collection = self.mongo.get_collection("projects")
            github_proj = await projects_collection.find_one({"name": "My Github"})

            new_proj = ProjectUpdateSchema(
                id=str(github_proj["_id"]),
                name=data.name,
                description=data.description,
                imageUrl=data.imageUrl,
                projectUrl=data.projectUrl,
                technologies=data.technologies,
                featured=data.featured,
                status=data.status,
                githubUrl=data.githubUrl,
            )

            insert_success = await self.update_project(new_proj)

            if insert_success == "Project updated successfully":
                del github_proj["_id"]
                await projects_collection.insert_one(github_proj)
                return "Project created successfully"

            raise HTTPException(status_code=500, detail="Failed to insert project")
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while creating project: {e}",
            ) from e

    async def update_project(self, data: ProjectUpdateSchema) -> str:
        try:
            projects_collection = self.mongo.get_collection("projects")
            project: ProjectSchema = await projects_collection.find_one(
                {"_id": ObjectId(data.id)}
            )
            if not project:
                raise HTTPException(status_code=404, detail="Project not found")

            data.technologies = [ObjectId(i) for i in data.technologies]
            await projects_collection.update_one(
                {"_id": ObjectId(data.id)},
                {
                    "$set": {
                        "name": data.name if data.name is not None else project["name"],
                        "description": (
                            data.description
                            if data.description is not None
                            else project["description"]
                        ),
                        "imageUrl": (
                            data.imageUrl
                            if data.imageUrl is not None
                            else project["imageUrl"]
                        ),
                        "projectUrl": (
                            data.projectUrl
                            if data.projectUrl is not None
                            else project["projectUrl"]
                        ),
                        "technologies": (
                            data.technologies
                            if data.technologies is not None
                            else project["technologies"]
                        ),
                        "featured": (
                            data.featured
                            if data.featured is not None
                            else project["featured"]
                        ),
                        "status": (
                            data.status
                            if data.status is not None
                            else project["status"]
                        ),
                        "githubUrl": (
                            data.githubUrl
                            if data.githubUrl is not None
                            else project["githubUrl"]
                        ),
                    }
                },
            )
            return "Project updated successfully"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while updating project: {e}",
            ) from e

    async def delete_project(self, project_id: str):
        try:
            _id = ObjectId(project_id)
            projects_collection = self.mongo.get_collection("projects")
            experience_collection = self.mongo.get_collection("experiences")

            await gather(
                projects_collection.delete_one({"_id": _id}),
                experience_collection.update_many(
                    {"projects": _id}, {"$pull": {"projects": _id}}
                ),
            )

            return "Project deleted"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while deleting project: {e}",
            ) from e

    # Controllers to perform CRUD operations on technologies collection

    async def get_technologies(self) -> list[TechnologySchema]:
        try:
            technologies_collection = self.mongo.get_collection("technologies")
            if not (
                technologies := await technologies_collection.find({}).to_list(
                    length=None
                )
            ):
                raise HTTPException(status_code=404, detail="No technologies found")
            for technology in technologies:
                technology["_id"] = str(technology["_id"])
            return technologies
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while fetching technologies: {e}",
            ) from e

    async def create_technology(self, data: TechnologyCreateSchema) -> str:
        try:
            technologies_collection = self.mongo.get_collection("technologies")
            await technologies_collection.insert_one(data.model_dump())
            return "Technology created successfully"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while creating technology: {e}",
            ) from e

    async def update_technology(self, data: TechnologyUpdateSchema) -> str:
        try:
            technologies_collection = self.mongo.get_collection("technologies")
            technology: TechnologySchema = await technologies_collection.find_one(
                {"_id": ObjectId(data.id)}
            )
            if not technology:
                raise HTTPException(status_code=404, detail="Technology not found")
            await technologies_collection.update_one(
                {"_id": ObjectId(data.id)},
                {
                    "$set": {
                        "name": (
                            data.name if data.name is not None else technology["name"]
                        ),
                        "imageUrl": (
                            data.imageUrl
                            if data.imageUrl is not None
                            else technology["imageUrl"]
                        ),
                        "category": (
                            data.category
                            if data.category is not None
                            else technology["category"]
                        ),
                    }
                },
            )
            return "Technology updated successfully"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while updating technology: {e}",
            ) from e

    async def delete_technology(self, technology_id: str) -> str:
        try:
            tech_id = ObjectId(technology_id)
            technologies_collection = self.mongo.get_collection("technologies")
            projects_collection = self.mongo.get_collection("projects")
            experience_collection = self.mongo.get_collection("experiences")

            await gather(
                technologies_collection.delete_one({"_id": tech_id}),
                projects_collection.update_many(
                    {"technologies": tech_id}, {"$pull": {"technologies": tech_id}}
                ),
                experience_collection.update_many(
                    {"technologies": tech_id}, {"$pull": {"technologies": tech_id}}
                ),
            )

            return "Technology deleted"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while deleting technology: {e}",
            ) from e

    # Controllers to perform CRUD operations on experiences_collection collection

    async def get_experiences(self) -> list[ExperienceSchema]:
        try:
            experience_collection = self.mongo.get_collection("experiences")
            if not (
                experiences := await experience_collection.find({}).to_list(length=None)
            ):
                raise HTTPException(status_code=404, detail="No experience found")

            for experience in experiences:
                experience["_id"] = str(experience["_id"])
                experience["projects"] = [str(i) for i in experience["projects"]]
                experience["technologies"] = [
                    str(i) for i in experience["technologies"]
                ]

            return experiences
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while fetching experiences: {e}",
            ) from e

    async def create_experience(self, data: ExperienceCreateSchema) -> str:
        try:
            experiences_collection = self.mongo.get_collection("experiences")
            data.projects = [ObjectId(i) for i in data.projects]
            data.technologies = [ObjectId(i) for i in data.technologies]
            await experiences_collection.insert_one(data.model_dump())
            return "Experience created successfully"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while creating experience: {e}",
            ) from e

    async def update_experience(self, data: ExperienceUpdateSchema) -> str:
        try:
            experiences_collection = self.mongo.get_collection("experiences")
            experience: ExperienceSchema = await experiences_collection.find_one(
                {"_id": ObjectId(data.id)}
            )
            if not experience:
                raise HTTPException(status_code=404, detail="Experience not found")
            data.projects = [ObjectId(i) for i in data.projects]
            data.technologies = [ObjectId(i) for i in data.technologies]
            await experiences_collection.update_one(
                {"_id": ObjectId(data.id)},
                {
                    "$set": {
                        "position": (
                            data.position
                            if data.position is not None
                            else experience["position"]
                        ),
                        "company": (
                            data.company
                            if data.company is not None
                            else experience["company"]
                        ),
                        "start": (
                            data.start
                            if data.start is not None
                            else experience["start"]
                        ),
                        "end": data.end if data.end is not None else experience["end"],
                        "details": (
                            data.details
                            if data.details is not None
                            else experience["details"]
                        ),
                        "projects": (
                            data.projects
                            if data.projects is not None
                            else experience["projects"]
                        ),
                        "technologies": (
                            data.technologies
                            if data.technologies is not None
                            else experience["technologies"]
                        ),
                    }
                },
            )
            return "Experience updated successfully"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while updating experience: {e}",
            ) from e

    async def delete_experience(self, experience_id: str):
        try:
            _id = ObjectId(experience_id)
            experiences_collection = self.mongo.get_collection("experiences")
            await experiences_collection.delete_one({"_id": _id})
            return "Experience deleted"
        except HTTPException as e:
            raise e
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"An error occurred while deleting experience: {e}",
            ) from e
