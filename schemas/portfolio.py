from pydantic import BaseModel, Field


class MessageSchema(BaseModel):
    id: str = Field(alias="_id")
    name: str
    email: str
    message: list[str]

    class Config:
        populate_by_name = True


class ProjectSchema(BaseModel):
    id: str = Field(alias="_id")
    name: str
    description: str
    imageUrl: str
    projectUrl: str | None = None
    technologies: list[str] = []
    featured: bool
    status: str
    githubUrl: str | None = None

    class Config:
        populate_by_name = True


class ProjectCreateSchema(BaseModel):
    name: str
    description: str
    imageUrl: str
    projectUrl: str | None = None
    technologies: list[str] = []
    featured: bool
    status: str
    githubUrl: str | None = None


class ProjectUpdateSchema(BaseModel):
    id: str
    name: str | None = None
    description: str | None = None
    imageUrl: str | None = None
    projectUrl: str | None = None
    technologies: list[str] = []
    featured: bool | None = None
    status: str | None = None
    githubUrl: str | None = None


class TechnologySchema(BaseModel):
    id: str = Field(alias="_id")
    name: str
    imageUrl: str
    category: str

    class Config:
        populate_by_name = True


class TechnologyCreateSchema(BaseModel):
    name: str
    imageUrl: str
    category: str


class TechnologyUpdateSchema(BaseModel):
    id: str
    name: str | None = None
    imageUrl: str | None = None
    category: str | None = None


class ExperienceCreateSchema(BaseModel):
    position: str
    company: str
    start: str
    end: str | None = None
    details: str
    projects: list[str] = []
    technologies: list[str] = []


class ExperienceUpdateSchema(BaseModel):
    id: str
    position: str | None = None
    company: str | None = None
    start: str | None = None
    end: str | None = None
    details: str | None = None
    projects: list[str] = []
    technologies: list[str] = []


class ExperienceSchema(BaseModel):
    id: str = Field(alias="_id")
    position: str
    company: str
    start: str
    end: str | None = None
    details: str
    projects: list[str] = []
    technologies: list[str] = []

    class Config:
        populate_by_name = True
