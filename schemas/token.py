from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    message: str = "Token created successfully"


class TokenPayload(BaseModel):
    subject: str = None
    expire: int = None
