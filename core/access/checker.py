from fastapi import Depends, HTTPException, status
from core.auth.dependencies import get_current_member
from core.access.permissions import Resource, Action, is_allowed
from core.db.members.models import Member


def CheckAccess(resource: Resource, action: Action):
    """
    Dependency factory for route-level permission checks.

    Usage:
        @router.get("/", dependencies=[Depends(CheckAccess(Resource.Ledger, Action.Read))])

    Or inline:
        async def my_route(current_member: Member = Depends(CheckAccess(Resource.Ledger, Action.Read))):
    """
    def _check(current_member: Member = Depends(get_current_member)) -> Member:
        if not is_allowed(current_member.role, resource, action):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{current_member.role}' does not have {action} access to {resource}.",
            )
        return current_member

    _check.__name__ = f"check_{resource}_{action}"
    return _check
