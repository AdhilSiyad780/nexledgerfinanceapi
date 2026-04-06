from typing import List, Optional
from fastapi import HTTPException, status
from core.db.members import repository as repo
from core.db.members.models import Member
from members.schemas import MemberCreate, MemberUpdate


def get_all_members(
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
) -> List[Member]:
    return repo.get_all(limit=limit, offset=offset, search=search, role=role, is_active=is_active)


def get_member(member_id: int) -> Member:
    member = repo.get_by_id(member_id)
    if not member:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
    return member


def create_member(data: MemberCreate) -> Member:
    if repo.get_by_email(data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    return repo.create(full_name=data.full_name, email=data.email, password=data.password)


def update_member(member_id: int, data: MemberUpdate) -> Member:
    member = repo.update(member_id, **data.model_dump(exclude_none=True))
    if not member:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
    return member


def remove_member(member_id: int) -> None:
    if not repo.soft_delete(member_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Member not found")
