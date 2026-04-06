from pydantic import BaseModel
from typing import List
from enum import Enum


class Role(str, Enum):
    admin = "admin"
    auditor = "auditor"
    viewer = "viewer"


class AccessPolicy(BaseModel):
    member_id: int
    role: Role
    resource: str


class AccessPolicyCreate(BaseModel):
    member_id: int
    role: Role
    resource: str


class AccessPolicyResponse(BaseModel):
    id: int
    member_id: int
    role: Role
    resource: str

    class Config:
        from_attributes = True
