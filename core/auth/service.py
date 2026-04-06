from datetime import datetime, timedelta
from typing import Optional
import bcrypt
from jose import JWTError, jwt
from core.auth.schemas import SessionData
from core.db.members import repository as member_repo
from core.db.members.models import Member

JWT_SECRET = "nexledger-secret-change-in-production"
JWT_ALGORITHM = "HS256"
TOKEN_LIFETIME_MINUTES = 60


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


def authenticate_member(email: str, password: str) -> Optional[Member]:
    """Check email + password against the members DB."""
    member = member_repo.get_by_email(email)
    if not member:
        return None
    if not verify_password(password, member.hashed_password):
        return None
    return member


def issue_token(payload: dict, expires_delta: Optional[timedelta] = None) -> str:
    data = payload.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=TOKEN_LIFETIME_MINUTES))
    data.update({"exp": expire})
    return jwt.encode(data, JWT_SECRET, algorithm=JWT_ALGORITHM)


def parse_token(token: str) -> Optional[SessionData]:
    try:
        decoded = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        email: str = decoded.get("sub")
        if email is None:
            return None
        return SessionData(email=email)
    except JWTError:
        return None
