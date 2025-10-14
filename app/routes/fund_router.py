from fastapi import APIRouter
from app.endpoints.fund_endpoints import router

fund_router = APIRouter()
fund_router.include_router(router)
