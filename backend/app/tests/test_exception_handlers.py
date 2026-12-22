
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from backend.app.core.exception_handlers import register_exception_handlers


app = FastAPI()

register_exception_handlers(app)


@app.get("/test-integrity-error")
def trigger_integrity_error():
    raise IntegrityError(
        "INSERT statement",
        {},
        Exception("duplicate key value")
    )


@app.get("/test-database-error")
def trigger_database_error():
    raise SQLAlchemyError("Internal database details")


client = TestClient(app, raise_server_exceptions=False)


def test_integrity_error_returns_409():
    response = client.get("/test-integrity-error")

    assert response.status_code == 409
    assert response.json() == {
        "detail": "The request conflicts with existing data"
    }


def test_database_error_returns_500():
    response = client.get("/test-database-error")

    assert response.status_code == 500
    assert response.json() == {
        "detail": "A database error has occured"
    }


def test_database_error_does_not_expose_internal_details():
    response = client.get("/test-database-error")

    assert "Internal database details" not in response.text
