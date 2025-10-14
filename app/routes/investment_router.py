from fastapi import APIRouter
from app.endpoints.investment_endpoints import router

investment_router = APIRouter()
investment_router.include_router(router)
