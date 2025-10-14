from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import create_async_engine
from app.database import engine, async_session_maker
from app.models import Base
from app.routes import fund_router, investor_router, investment_router
from app.seed import seed_database

app = FastAPI(
    title="Titanbay Private Market API",
    description="RESTful API for managing private market funds, investors, and investments",
    version="1.0.0"
)

# Add CORS middleware (a browser security feature that allows or restricts resources on a web page to be requested from another domain)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, this should be restricted to the allowed origins that can access the API
    allow_credentials=True,
    allow_methods=["*"], # In production, this should be restricted to the allowed HTTP methods (i.e. GET, POST, PUT, DELETE) that can be used
    allow_headers=["*"], 
)

# Include routers (collections of endpoints that are related to a specific resource)
app.include_router(fund_router)
app.include_router(investor_router)
app.include_router(investment_router)

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Titanbay Private Market API",
        "version": "1.0.0",
        "docs": "/docs"
    }

# When the application starts, release a database connection to create the database tables and populate the database with sample data (if it's the first time the application runs, otherwise we skip)
# Note: By design, the app will only start accepting requests after the startup event is complete
@app.on_event("startup")
async def startup_event():
    """Create database tables and seed with sample data on startup"""
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Seed database with sample data
    async with async_session_maker() as session:
        await seed_database(session)
