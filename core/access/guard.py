from fastapi import APIRouter, Depends
from core.access.permissions import PermissionChecker, Resource, Action


def Guard(resource: Resource, action: Action):
    """
    Decorator to attach permission metadata to a route handler.
    Used in conjunction with GuardedRouter.
    """
    def decorator(func):
        func._permission_meta = (resource, action)
        return func
    return decorator


class GuardedRouter(APIRouter):
    """
    A custom APIRouter that automatically injects PermissionChecker
    dependencies if a route handler is decorated with @Guard.
    """
    def add_api_route(self, path: str, endpoint, **kwargs):
        if hasattr(endpoint, "_permission_meta"):
            resource, action = endpoint._permission_meta
            perm_dep = Depends(PermissionChecker(resource, action))

            if "dependencies" not in kwargs or kwargs["dependencies"] is None:
                kwargs["dependencies"] = []

            kwargs["dependencies"].append(perm_dep)

        return super().add_api_route(path, endpoint, **kwargs)
