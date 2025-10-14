from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database import get_async_session
from app.services.fund_service import FundService
from app.schemas.fund import FundCreatePayload, FundUpdatePayload, FundResponse
from app.utils.validate_uuid import validate_uuid

router = APIRouter(prefix="/funds", tags=["funds"])

@router.get("/", response_model=List[FundResponse], status_code=status.HTTP_200_OK)
async def get_funds(session: AsyncSession = Depends(get_async_session)): # This is a dependency injection - `get_async_session`  will automatically manage the session lifecycle (opening and closing)
    """Get all funds"""
    service = FundService(session)
    funds = await service.get_funds()
    return funds

@router.post("/", response_model=FundResponse, status_code=status.HTTP_201_CREATED)
async def create_fund(
    fund_data: FundCreatePayload,
    session: AsyncSession = Depends(get_async_session)
):
    """Create a new fund"""
    service = FundService(session)
    fund = await service.create_fund(fund_data)
    return fund

@router.get("/{fund_id}", response_model=FundResponse, status_code=status.HTTP_200_OK)
async def get_fund(
    fund_id: str,
    session: AsyncSession = Depends(get_async_session)
):
    """Get a specific fund by ID"""
    # Validate and convert UUID
    fund_uuid = validate_uuid(fund_id)
    if not fund_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid UUID format"
        )
    
    service = FundService(session)
    fund = await service.get_fund(fund_uuid)
    if not fund:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fund not found"
        )
    return fund

@router.put("/{fund_id}", response_model=FundResponse, status_code=status.HTTP_200_OK)
async def update_fund(
    fund_id: str,
    fund_data: FundUpdatePayload,
    session: AsyncSession = Depends(get_async_session)
):
    """Update an existing fund"""
    # Validate and convert UUID
    fund_uuid = validate_uuid(fund_id)
    if not fund_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid UUID format"
        )
    
    service = FundService(session)
    fund = await service.update_fund(fund_uuid, fund_data)
    if not fund:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fund not found"
        )
    return fund
