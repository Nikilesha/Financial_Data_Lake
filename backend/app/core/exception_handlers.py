import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from backend.app.core.logging_config import logger

def register_exception_handlers(app:FastAPI):
    @app.exception_handler(IntegrityError)
    async def integrity_error_handler(
        request:Request,
        exc:IntegrityError
    ):
        logger.exception("Database integrity error")

        return JSONResponse(
            status_code=409,
            content = {
                "detail":"The request conflicts with existing data"
            }
        )
    @app.exception_handler(SQLAlchemyError)
    async def database_error_handler(
            request:Request,
            exc:SQLAlchemyError
    ):
        logger.exception("Database operation failed")

        return JSONResponse(
            status_code=500,
            content={
                "detail":"A database error has occured"
            }
        )