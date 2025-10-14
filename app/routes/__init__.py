from .fund_router import router as fund_router
from .investor_router import router as investor_router
from .investment_router import router as investment_router

__all__ = ["fund_router", "investor_router", "investment_router"]
