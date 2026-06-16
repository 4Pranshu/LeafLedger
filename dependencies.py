from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlmodel import Session
from models.user import User
from database import get_session

security = HTTPBearer()


def get_current_user(
        token: HTTPAuthorizationCredentials = Depends(security),
        session: Session = Depends(get_session())
):
    pass
