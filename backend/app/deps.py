from fastapi import Depends, Header, HTTPException, status
from sqlmodel import Session
from .db import get_session
from .config import settings


def session_dep(session: Session = Depends(get_session)) -> Session:
    return session


def verify_admin_token(x_admin_token: str | None = Header(default=None)) -> None:
    if x_admin_token != settings.admin_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing admin token",
        )
