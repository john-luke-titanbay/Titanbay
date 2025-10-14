from uuid import UUID
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.investor import Investor
from app.schemas.investor import InvestorCreatePayload

class InvestorService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_investors(self) -> List[Investor]:
        """Fetch all investors"""
        result = await self.session.execute(select(Investor))
        return result.scalars().all()

    async def get_investor(self, investor_id: UUID) -> Optional[Investor]:
        """Fetch a specific investor by ID"""
        result = await self.session.execute(select(Investor).where(Investor.id == investor_id))
        return result.scalar_one_or_none()

    async def create_investor(self, investor_data: InvestorCreatePayload) -> Investor:
        """Create a new investor"""
        investor = Investor(**investor_data.dict())
        self.session.add(investor)
        await self.session.commit()
        await self.session.refresh(investor)
        return investor
