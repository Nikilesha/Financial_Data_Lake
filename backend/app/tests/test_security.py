import pytest
import jwt

from datetime import datetime, timedelta, timezone

from app.core.security import(
    get_password_hash,
    verify_password,
    create_access_token,
    verify_access_token
)

from app.core.config import settings

def test_password_is_hashed():
    password = "TestPassword"
    hashed_password = get_password_hash(password)

    assert hashed_password != password
    assert isinstance(hashed_password,str)

def test_correct_password_verification():
    password = "TestPassword"
    hashed_password = get_password_hash(password)

    assert verify_password(password, hashed_password) is True

def test_incorrect_password_verification():
    hashed_password = get_password_hash("TestPassword")

    assert verify_password("WrongPassword",hashed_password) is False


def test_same_password_generates_same_hash():
    password = "TestPassword"

    first_hash = get_password_hash(password)
    second_hash = get_password_hash(password)

    assert first_hash != second_hash


# JWT Testing
def test_access_token_creation():
    token = create_access_token(
        data = {"sub":"1"}
    )

    assert isinstance(token,str)
    assert len(token) >0

def test_valid_access_token_verification():
    token = create_access_token(
        data = {"sub":"1"}
    )

    payload = verify_access_token(token)

    assert payload["sub"] == "1"
    assert "iat" in payload
    assert "exp" in payload


def test_tampered_access_token():
    token = create_access_token(
        data={"sub":"1"}
    )

    parts = token.split(".")

    parts[2] = ("A" if parts[2][0] != "A" else "B") + parts[2][1:]

    tampered_token = ".".join(parts)

    with pytest.raises(ValueError):
        verify_access_token(tampered_token)


def test_expired_access_token():
    now = datetime.now(timezone.utc)

    expired_token = jwt.encode(
    {
        "sub":"1",
        "iat":now - timedelta(minutes=10),
        "exp":now - timedelta(minutes=5)
    },
        settings.jwt_secret_key,
        algorithm=settings.jwt_algorithm
    )

    with pytest.raises(ValueError):
        verify_access_token(expired_token)

def test_token_without_subject():
    token = create_access_token(
        data={"username":"test_user"}
    )

    with pytest.raises(ValueError,match="Token subject is missing"):
        verify_access_token(token)

def test_malformed_access_token():
    with pytest.raises(ValueError, match="Invalid or expired access token"):
        verify_access_token("this-is-not-a-valid-jwt")