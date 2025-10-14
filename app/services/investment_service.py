from uuid import UUID
from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.fund import Fund
from app.models.investor import Investor
from app.models.investment import Investment
from app.schemas.investment import InvestmentCreatePayload
from app.services.fund_service import FundService
from app.services.investor_service import InvestorService

class InvestmentService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_investments_by_fund(self, fund_id: UUID) -> Optional[List[Investment]]:
        """Fetch all investments for a specific fund"""
        # Verify fund exists
        fund_service = FundService(self.session)
        fund = await fund_service.get_fund(fund_id)
        if not fund:
            return None

        result = await self.session.execute(
            select(Investment)
            .where(Investment.fund_id == fund_id)
        )
        return result.scalars().all()

    async def create_investment(self, fund_id: UUID, investment_data: InvestmentCreatePayload) -> Optional[Investment]:
        """Create a new investment for a specific fund"""
        # Verify fund exists to ensure investment is made into an existing fund (also enforced by the foreign key constraint in the database schema)
        fund_service = FundService(self.session)
        fund = await fund_service.get_fund(fund_id)
        if not fund:
            return None
        
        # Verify investor exists to ensure investment is made by an existing investor (also enforced by the foreign key constraint in the database schema)
        investor_service = InvestorService(self.session)
        investor = await investor_service.get_investor(investment_data.investor_id)
        if not investor:
            return None
        
        # We need to manually create the investment object because the 'fund_id' does not exist in the payload (it is a path parameter)
        investment = Investment(
            fund_id=fund_id,
            investor_id=UUID(investment_data.investor_id), # This is a string (JSON body) so it needs to be converted to a UUID to match the database schema
            amount_usd=investment_data.amount_usd,
            investment_date=investment_data.investment_date
        )
        
        self.session.add(investment)
        await self.session.commit()
        await self.session.refresh(investment)
        return investment
