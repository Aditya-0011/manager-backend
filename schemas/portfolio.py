from pydantic import BaseModel, Field

class Message_Schema(BaseModel):
    id: str = Field(alias="_id")
    name: str
    email: str
    message: list[str]

    class Config:
        populate_by_name = True

class Project_Schema(BaseModel):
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

class Project_Create_Schema(BaseModel):
    name: str
    description: str
    imageUrl: str
    projectUrl: str | None = None
    technologies: list[str] = []
    featured: bool
    status: str
    githubUrl: str | None = None

class Project_Update_Schema(BaseModel):
    id: str
    name: str | None = None
    description: str | None = None
    imageUrl: str | None = None
    projectUrl: str | None = None
    technologies: list[str] = []
    featured: bool | None = None
    status: str | None = None
    githubUrl: str | None = None

class Technology_Schema(BaseModel):
    id: str = Field(alias="_id")
    name: str
    imageUrl: str
    category: str

    class Config:
        populate_by_name = True

class Technology_Create_Schema(BaseModel):
    name: str
    imageUrl: str
    category: str

class Technology_Update_Schema(BaseModel):
    id: str
    name: str | None = None
    imageUrl: str | None = None
    category: str | None = None

class Experience_Create_Schema(BaseModel):
    position: str
    company: str
    start: str
    end: str
    projects: list[str] = []
    technologies: list[str] = []

class Experience_Update_Schema(BaseModel):
    id: str
    position: str | None = None
    company: str | None = None
    start: str | None = None
    end: str | None = None
    projects: list[str] = []
    technologies: list[str] = []

class Experience_Schema(BaseModel):
    id: str = Field(alias="_id")
    position: str
    company: str
    start: str
    end: str
    projects: list[str] = []
    technologies: list[str] = []

    class Config:
        populate_by_name = True