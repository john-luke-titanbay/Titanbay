from .fund_endpoints import router as fund_router
from .investor_endpoints import router as investor_router
from .investment_endpoints import router as investment_router

__all__ = ["fund_router", "investor_router", "investment_router"]
