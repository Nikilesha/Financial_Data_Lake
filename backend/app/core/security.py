from pwdlib import PasswordHash
from datetime import datetime , timedelta , timezone
from app.core.config import settings

import jwt


password_hash = PasswordHash.recommended()

def get_password_hash(password:str) -> str:
    return password_hash.hash(password)

def verify_password(
    plain_text: str,
    hash_text: str
) -> bool:
    return password_hash.verify(
        plain_text,
        hash_text
    )


def create_access_token(data:dict) ->str:
    to_encode = data.copy()


    now = datetime.now(timezone.utc)
    expire = now + timedelta(
        minutes = settings.access_token_expire_minutes
    )

    to_encode.update({
        "iat": now,
        "exp": expire
    })

    encoded_jwt = jwt.encode(
        to_encode,
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm
    )

    return encoded_jwt


def verify_access_token(token:str) -> dict:
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret_key,
            algorithms = [settings.jwt_algorithm]
        ) 

        user_id = payload.get("sub")

        if user_id is None:
            raise ValueError("Token subject is missing")

        return payload

    except jwt.InvalidTokenError:
        raise ValueError("Invalid or expired access token")
