from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db.orm_models import User
from app.core.security import verify_access_token

bearer_scheme = HTTPBearer(auto_error = False)

def get_current_user(
        credentials:HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
        db: Session = Depends(get_db)
) -> User:

    if credentials is None:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail = "Authorization credentials are missing",
            headers={"WWW-AUTHENTICATE":"Bearer"}
        )

    try:
        payload = verify_access_token(credentials.credentials)
        user_id = int(payload["sub"])

    except (ValueError, KeyError,TypeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid or expired access token",
            headers={"WWW-authenticate":"Bearer"}
        )

    user = db.get(User,user_id)

    if user is None:
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-authenticate": "Bearer"}
        )

    return user