from fastapi import APIRouter

from app.api.v1.endpoints import health,customers,vendors,auth

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(customers.router)
api_router.include_router(vendors.router)
api_router.include_router(auth.router)

