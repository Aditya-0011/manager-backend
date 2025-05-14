from typing import Annotated
from pydantic import BaseModel, EmailStr, StringConstraints


class LoginSchema(BaseModel):
    email: EmailStr
    password: Annotated[str, StringConstraints(strip_whitespace=True, min_length=8)]
