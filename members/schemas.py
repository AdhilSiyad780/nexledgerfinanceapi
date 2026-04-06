from pydantic import BaseModel, EmailStr
from typing import Optional
from core.access.roles import Role


class MemberCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: Role = Role.viewer


class MemberUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    role: Optional[Role] = None


class MemberResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    is_active: bool
    role: Role

    class Config:
        from_attributes = True
