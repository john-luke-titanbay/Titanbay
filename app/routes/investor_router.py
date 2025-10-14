from fastapi import APIRouter
from app.endpoints.investor_endpoints import router

investor_router = APIRouter()
investor_router.include_router(router)
