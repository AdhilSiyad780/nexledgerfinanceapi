from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from core.auth import service
from core.db.members import repository as member_repo
from core.db.members.models import Member

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_member(token: str = Depends(oauth2_scheme)) -> Member:
    """FastAPI dependency — validates JWT and returns the logged-in Member."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    session = service.parse_token(token)
    if not session or not session.email:
        raise credentials_exception

    member = member_repo.get_by_email(session.email)
    if not member:
        raise credentials_exception
    if not member.is_active:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Inactive account")
    return member
