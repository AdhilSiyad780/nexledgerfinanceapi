from enum import Enum
from fastapi import Depends, HTTPException, status
from core.access.roles import Role
from core.auth.dependencies import get_current_member
from core.db.members.models import Member


class Resource(str, Enum):
    Overview = "Overview"
    Ledger = "Ledger"
    Member = "Member"
    Reports = "Reports"


class Action(str, Enum):
    Read = "Read"
    Create = "Create"
    Update = "Update"
    Delete = "Delete"


# Permission matrix: role → set of (Resource, Action) tuples allowed
PERMISSIONS: dict[Role, set[tuple[Resource, Action]]] = {
    Role.viewer: {
        (Resource.Overview, Action.Read),
    },
    Role.auditor: {
        (Resource.Overview, Action.Read),
        (Resource.Ledger, Action.Read),
        (Resource.Reports, Action.Read),
        (Resource.Member, Action.Read),
    },
    Role.admin: {
        # Overview
        (Resource.Overview, Action.Read),
        # Ledger — full CRUD
        (Resource.Ledger, Action.Read),
        (Resource.Ledger, Action.Create),
        (Resource.Ledger, Action.Update),
        (Resource.Ledger, Action.Delete),
        # Members — full CRUD
        (Resource.Member, Action.Read),
        (Resource.Member, Action.Create),
        (Resource.Member, Action.Update),
        (Resource.Member, Action.Delete),
        # Reports
        (Resource.Reports, Action.Read),
    },
}


def is_allowed(role: Role, resource: Resource, action: Action) -> bool:
    return (resource, action) in PERMISSIONS.get(role, set())


class PermissionChecker:
    def __init__(self, resource: Resource, action: Action):
        self.resource = resource
        self.action = action

    def __call__(self, member: Member = Depends(get_current_member)):
        if not is_allowed(member.role, self.resource, self.action):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not enough permissions",
            )
        return member
