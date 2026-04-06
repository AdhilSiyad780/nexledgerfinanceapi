from pydantic import BaseModel, EmailStr
from typing import Optional


class SessionData(BaseModel):
    email: Optional[str] = None


class BearerToken(BaseModel):
    access_token: str
    token_type: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str
