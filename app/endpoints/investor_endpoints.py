from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database import get_async_session
from app.services.investor_service import InvestorService
from app.schemas.investor import InvestorCreatePayload, InvestorResponse

router = APIRouter(prefix="/investors", tags=["investors"])

@router.get("/", response_model=List[InvestorResponse], status_code=status.HTTP_200_OK)
async def get_investors(session: AsyncSession = Depends(get_async_session)):
    """Get all investors"""
    service = InvestorService(session)
    investors = await service.get_investors()
    return investors

@router.post("/", response_model=InvestorResponse, status_code=status.HTTP_201_CREATED)
async def create_investor(
    investor_data: InvestorCreatePayload,
    session: AsyncSession = Depends(get_async_session)
):
    """Create a new investor"""
    try:
        service = InvestorService(session)
        investor = await service.create_investor(investor_data)
        return investor
    except IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Investor with this email already exists"
        )
