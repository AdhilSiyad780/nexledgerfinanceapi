from typing import List, Optional
import bcrypt
from sqlalchemy import func
from core.db.connection import db_session
from core.db.members.models import Member


def _hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def _check_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode(), hashed.encode())


def get_all(
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
) -> List[Member]:
    with db_session() as db:
        query = db.query(Member).filter(Member.deleted_at == None)

        if search:
            pattern = f"%{search}%"
            query = query.filter(
                (Member.full_name.ilike(pattern)) | (Member.email.ilike(pattern))
            )

        if role:
            query = query.filter(Member.role == role)

        if is_active is not None:
            query = query.filter(Member.is_active == is_active)

        return query.offset(offset).limit(limit).all()


def get_by_id(member_id: int) -> Optional[Member]:
    with db_session() as db:
        return db.query(Member).filter(Member.id == member_id, Member.deleted_at == None).first()


def get_by_email(email: str) -> Optional[Member]:
    with db_session() as db:
        return db.query(Member).filter(Member.email == email, Member.deleted_at == None).first()


def create(full_name: str, email: str, password: str) -> Member:
    with db_session() as db:
        member = Member(
            full_name=full_name,
            email=email,
            hashed_password=_hash_password(password),
        )
        db.add(member)
        db.flush()
        db.refresh(member)
        return member


def update(member_id: int, **kwargs) -> Optional[Member]:
    with db_session() as db:
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            return None
        if "password" in kwargs:
            kwargs["hashed_password"] = _hash_password(kwargs.pop("password"))
        for key, value in kwargs.items():
            if value is not None:
                setattr(member, key, value)
        db.flush()
        db.refresh(member)
        return member


def delete(member_id: int) -> bool:
    with db_session() as db:
        member = db.query(Member).filter(Member.id == member_id).first()
        if not member:
            return False
        db.delete(member)
        return True


def soft_delete(member_id: int) -> bool:
    with db_session() as db:
        member = db.query(Member).filter(Member.id == member_id, Member.deleted_at == None).first()
        if not member:
            return False
        member.deleted_at = func.now()
        return True
