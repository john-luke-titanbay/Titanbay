from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database import get_async_session
from app.services.investment_service import InvestmentService
from app.schemas.investment import InvestmentCreatePayload, InvestmentResponse
from app.utils.validate_uuid import validate_uuid

router = APIRouter(prefix="/funds", tags=["investments"])

@router.get("/{fund_id}/investments", response_model=List[InvestmentResponse])
async def get_fund_investments(
    fund_id: str,
    session: AsyncSession = Depends(get_async_session)
):
    """Fetch all investments for a specific fund"""
    # Validate and convert UUID
    fund_uuid = validate_uuid(fund_id)
    if not fund_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid fund UUID format"
        )
    
    service = InvestmentService(session)
    investments = await service.get_investments_by_fund(fund_uuid)
    
    if investments is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fund not found"
        )
    
    return investments

@router.post("/{fund_id}/investments", response_model=InvestmentResponse, status_code=status.HTTP_201_CREATED)
async def create_fund_investment(
    fund_id: str,
    investment_data: InvestmentCreatePayload,
    session: AsyncSession = Depends(get_async_session)
):
    """Create a new investment for a specific fund"""
    # Validate and convert UUIDs
    fund_uuid = validate_uuid(fund_id)
    if not fund_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid fund UUID format"
        )
    
    investor_uuid = validate_uuid(investment_data.investor_id)
    if not investor_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid investor UUID format"
        )
    
    service = InvestmentService(session)
    investment = await service.create_investment(fund_uuid, investment_data)
    
    if investment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Fund or investor not found"
        )
    
    return investment
