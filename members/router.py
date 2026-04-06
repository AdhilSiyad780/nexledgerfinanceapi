from typing import List, Optional
from core.access.guard import GuardedRouter, Guard
from core.access.permissions import Resource, Action
from members.schemas import MemberCreate, MemberUpdate, MemberResponse
import members.service as service

router = GuardedRouter()


# Public — anyone can self-register
@router.post("/", response_model=MemberResponse, status_code=201)
async def create_member(data: MemberCreate):
    return service.create_member(data)


# Protected — require valid JWT and Read permission
@router.get("/", response_model=List[MemberResponse])
@Guard(Resource.Member, Action.Read)
async def list_members(
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
):
    return service.get_all_members(limit=limit, offset=offset, search=search, role=role, is_active=is_active)


@router.get("/{member_id}", response_model=MemberResponse)
@Guard(Resource.Member, Action.Read)
async def get_member(member_id: int):
    return service.get_member(member_id)


@router.put("/{member_id}", response_model=MemberResponse)
@Guard(Resource.Member, Action.Update)
async def update_member(member_id: int, data: MemberUpdate):
    return service.update_member(member_id, data)


@router.delete("/{member_id}", status_code=204)
@Guard(Resource.Member, Action.Delete)
async def delete_member(member_id: int):
    service.remove_member(member_id)
