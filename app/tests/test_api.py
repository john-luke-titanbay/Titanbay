import pytest
import httpx
from decimal import Decimal
from datetime import date
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import get_async_session
from app.models import Base
from app.models.fund import Fund, FundStatus
from app.models.investor import Investor, InvestorType
from app.models.investment import Investment

# Test database URL
TEST_DATABASE_URL = "postgresql+asyncpg://titanbay:titanbay@db:5432/titanbay"

# Create test engine
test_engine = create_async_engine(TEST_DATABASE_URL, echo=True)
TestSessionLocal = sessionmaker(
    class_=AsyncSession,
    bind=test_engine,
    expire_on_commit=False
)

async def override_get_async_session():
    async with TestSessionLocal() as session:
        yield session

app.dependency_overrides[get_async_session] = override_get_async_session

@pytest.fixture(scope="function")
async def setup_test_db():
    """Setup test database for each test"""
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

@pytest.fixture
def client():
    """
    Create test client
    This is a class that simulates making HTTP requests to the API without running the actual server
    """
    return TestClient(app)

@pytest.mark.asyncio
async def test_create_and_get_fund(client, setup_test_db):
    """Test creating and retrieving a fund"""
    fund_data = {
        "name": "Test Fund",
        "description": "A test fund",
        "target_size_usd": "10000000.00",
        "vintage_year": 2023,
        "status": "Fundraising"
    }
    
    # Create fund
    response = client.post("/funds/", json=fund_data)

    # Check if the fund was created successfully
    assert response.status_code == 201
    
    fund = response.json()

    # Check if fields have been assigned correctly
    assert fund["name"] == "Test Fund"
    assert fund["target_size_usd"] == "10000000.00"
    assert "id" in fund
    
    # Get fund by ID
    fund_id = fund["id"]
    response = client.get(f"/funds/{fund_id}")
    assert response.status_code == 200 # Check if the fund was retrieved successfully
    
    retrieved_fund = response.json()
    assert retrieved_fund["name"] == "Test Fund"

@pytest.mark.asyncio
async def test_create_and_get_investor(client, setup_test_db):
    """Test creating and retrieving an investor"""
    investor_data = {
        "name": "Test Investor",
        "email": "test@example.com",
        "investor_type": "Individual"
    }
    
    response = client.post("/investors/", json=investor_data)

    assert response.status_code == 201
    
    investor = response.json()
    assert investor["name"] == "Test Investor"
    assert investor["email"] == "test@example.com"
    assert "id" in investor
    
    # Get all investors
    response = client.get("/investors/")
    assert response.status_code == 200
    
    investors = response.json()
    assert len(investors) == 1
    assert investors[0]["name"] == "Test Investor"

@pytest.mark.asyncio
async def test_create_investment(client, setup_test_db):
    """Test creating an investment"""
    fund_data = {
        "name": "Test Fund",
        "description": "A test fund",
        "target_size_usd": "10000000.00",
        "vintage_year": 2023,
        "status": "Fundraising"
    }
    
    # Create a fund
    response = client.post("/funds/", json=fund_data)
    assert response.status_code == 201
    fund = response.json()
    fund_id = fund["id"]
    
    investor_data = {
        "name": "Test Investor",
        "email": "test@example.com",
        "investor_type": "Individual"
    }
    
    # Create an investor
    response = client.post("/investors/", json=investor_data)
    assert response.status_code == 201
    investor = response.json()
    investor_id = investor["id"]
    
    # Create investment
    investment_data = {
        "investor_id": investor_id,
        "amount_usd": "1000000.00",
        "investment_date": "2023-06-15"
    }
    
    # Create investment
    response = client.post(f"/funds/{fund_id}/investments", json=investment_data)
    assert response.status_code == 201
    
    investment = response.json()
    assert investment["amount_usd"] == "1000000.00"
    assert investment["fund_id"] == fund_id
    assert investment["investor_id"] == investor_id
    
    # Get investments for the fund
    response = client.get(f"/funds/{fund_id}/investments")
    assert response.status_code == 200
    
    investments = response.json()
    assert len(investments) == 1
    assert investments[0]["amount_usd"] == "1000000.00"

@pytest.mark.asyncio
async def test_update_fund(client, setup_test_db):
    """Test updating a fund"""
    fund_data = {
        "name": "Test Fund",
        "description": "A test fund",
        "target_size_usd": "10000000.00",
        "vintage_year": 2023,
        "status": "Fundraising"
    }
    
    # Create fund
    response = client.post("/funds/", json=fund_data)
    assert response.status_code == 201
    fund = response.json()
    fund_id = fund["id"]
    
    # Update fund
    update_data = {
        "name": "Updated Fund",
        "status": "Investing"
    }
    
    response = client.put(f"/funds/{fund_id}", json=update_data)
    assert response.status_code == 200
    
    updated_fund = response.json()
    assert updated_fund["name"] == "Updated Fund"
    assert updated_fund["status"] == "Investing"

@pytest.mark.asyncio
async def test_validation_errors(client, setup_test_db):
    """Test validation error handling"""
    # Test invalid fund data
    invalid_fund_data = {
        "name": "",  # Empty name
        "target_size_usd": "-1000.00",  # Negative amount
        "vintage_year": 1800,  # Invalid year
    }
    
    response = client.post("/funds/", json=invalid_fund_data)
    assert response.status_code == 422  # Validation error
    
    # Test invalid investor data
    invalid_investor_data = {
        "name": "Test",
        "email": "invalid-email",  # Invalid email
        "investor_type": "InvalidType"  # Invalid type
    }
    
    response = client.post("/investors/", json=invalid_investor_data)
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_not_found_errors(client, setup_test_db):
    """Test 404 error handling"""
    # Test non-existent fund
    response = client.get("/funds/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    
    # Test non-existent fund for investment
    investment_data = {
        "investor_id": "00000000-0000-0000-0000-000000000000",
        "amount_usd": "1000000.00",
        "investment_date": "2023-06-15"
    }
    
    response = client.post("/funds/00000000-0000-0000-0000-000000000000/investments", json=investment_data)
    assert response.status_code == 400
