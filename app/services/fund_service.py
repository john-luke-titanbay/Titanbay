from uuid import UUID
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete

from app.models.fund import Fund
from app.schemas.fund import FundCreatePayload, FundUpdatePayload

class FundService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_funds(self) -> List[Fund]:
        """Fetch all funds"""
        result = await self.session.execute(select(Fund))
        # `scalars()` extracts the Fund objects (<ScalarResult object with Fund objects>)
        # `all()` converts the Fund objects into a list ([Fund1, Fund2, Fund3, ...])
        return result.scalars().all()

    async def create_fund(self, fund_data: FundCreatePayload) -> Fund:
        """Create a new fund"""
        fund = Fund(**fund_data.dict()) # `fund_data` is a Pydantic model, so we need to convert it to a dictionary 
        self.session.add(fund) # Add the fund to the session
        await self.session.commit() # The 'insert' operation
        await self.session.refresh(fund) # Update the fund object with the auto-generated values (i.e. id, created_at)
        return fund

    async def get_fund(self, fund_id: UUID) -> Optional[Fund]:
        """Fetch a specific fund by ID"""
        result = await self.session.execute(
            select(Fund).where(Fund.id == fund_id)
        )
        return result.scalar_one_or_none() # `scalar_one_or_none()` returns the first Fund object or None if no fund is found (i.e. incorrect 'id')

    async def update_fund(self, fund_id: UUID, fund_data: FundUpdatePayload) -> Optional[Fund]:
        """Update a fund"""
        fund = await self.get_fund(fund_id)
        if not fund:
            return None
        
        update_data = fund_data.dict(exclude_unset=True) # `exclude_unset=True` excludes fields that are not set in the update payload
        if update_data:
            await self.session.execute( # The 'update' operation
                update(Fund)
                .where(Fund.id == fund_id)
                .values(**update_data)
            )
            await self.session.commit()
            await self.session.refresh(fund) # Update the fund object with the auto-generated values (i.e. created_at)
        
        return fund
