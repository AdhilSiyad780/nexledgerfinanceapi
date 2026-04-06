from enum import Enum


class Role(str, Enum):
    viewer = "viewer"
    auditor = "auditor"
    admin = "admin"
