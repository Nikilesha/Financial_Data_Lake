from fastapi import FastAPI

from app.api.v1.router import api_router
from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers

app = FastAPI(
    title="Enterprise Financial Intelligence Platform",
    description="Financial data management and analytics API",
    version="1.0.0"
)

register_exception_handlers(app)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def root():
    return {
        "message": settings.app_name,
        "version": settings.app_version
    }