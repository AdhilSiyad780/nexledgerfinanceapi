from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from core.auth.schemas import BearerToken
from core.auth import service
from core.auth.dependencies import get_current_member
from core.db.members.models import Member
from members.schemas import MemberResponse

router = APIRouter()


@router.post("/login", response_model=BearerToken)
async def login(form: OAuth2PasswordRequestForm = Depends()):
    """OAuth2 login — use email in the 'username' field."""
    member = service.authenticate_member(email=form.username, password=form.password)
    if not member:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = service.issue_token(payload={"sub": member.email})
    return BearerToken(access_token=token, token_type="bearer")


@router.post("/logout")
async def logout():
    # Stateless JWT — client must discard the token
    return {"message": "Successfully logged out"}


@router.get("/me", response_model=MemberResponse)
async def me(current_member: Member = Depends(get_current_member)):
    """Returns the currently authenticated member."""
    return current_member
