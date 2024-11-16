from pydantic import BaseModel, EmailStr, constr

class Login_Schema(BaseModel):
    email: EmailStr
    password: constr(min_length=8)