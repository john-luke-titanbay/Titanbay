import asyncio
from decimal import Decimal
from datetime import date
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.fund import Fund, FundStatus
from app.models.investor import Investor, InvestorType
from app.models.investment import Investment

async def seed_database(session: AsyncSession):
    """Populate the database with sample data"""
    # Check if database is already seeded
    fund_count = await session.execute(select(func.count(Fund.id)))
    if fund_count.scalar() > 0:
        print("Database already contains data, skipping seeding")
        return
    
    print("Database is empty, seeding with sample data...")
    
    # Create 5 sample funds
    funds_data = [
        {
            "name": "Titanbay Growth Fund I",
            "target_size_usd": Decimal("100000000.00"),
            "vintage_year": 2023,
            "status": FundStatus.FUNDRAISING
        },
        {
            "name": "Titanbay Venture Capital Fund",
            "target_size_usd": Decimal("50000000.00"),
            "vintage_year": 2023,
            "status": FundStatus.INVESTING
        },
        {
            "name": "Titanbay Private Equity Fund II",
            "target_size_usd": Decimal("200000000.00"),
            "vintage_year": 2022,
            "status": FundStatus.CLOSED
        },
        {
            "name": "Titanbay Real Estate Fund",
            "target_size_usd": Decimal("75000000.00"),
            "vintage_year": 2024,
            "status": FundStatus.FUNDRAISING
        },
        {
            "name": "Titanbay Technology Fund",
            "target_size_usd": Decimal("30000000.00"),
            "vintage_year": 2024,
            "status": FundStatus.INVESTING
        }
    ]
    
    funds = []
    for fund_data in funds_data:
        fund = Fund(**fund_data)
        session.add(fund)
        funds.append(fund)
    
    await session.commit()
    for fund in funds:
        await session.refresh(fund)
    
    # Create 5 sample investors
    investors_data = [
        {
            "name": "John Smith",
            "email": "john.smith@example.com",
            "investor_type": InvestorType.INDIVIDUAL
        },
        {
            "name": "Acme Capital Partners",
            "email": "investments@acmecapital.com",
            "investor_type": InvestorType.INSTITUTION
        },
        {
            "name": "Sarah Johnson",
            "email": "sarah.johnson@email.com",
            "investor_type": InvestorType.INDIVIDUAL
        },
        {
            "name": "Global Investment Group",
            "email": "contact@globalinvestment.com",
            "investor_type": InvestorType.INSTITUTION
        },
        {
            "name": "Michael Chen",
            "email": "michael.chen@email.com",
            "investor_type": InvestorType.INDIVIDUAL
        }
    ]
    
    investors = []
    for investor_data in investors_data:
        investor = Investor(**investor_data)
        session.add(investor)
        investors.append(investor)
    
    await session.commit()
    for investor in investors:
        await session.refresh(investor)
    
    # Create 5 sample investments
    investments_data = [
        {
            "fund_id": funds[0].id,
            "investor_id": investors[0].id,
            "amount_usd": Decimal("5000000.00"),
            "investment_date": date(2023, 6, 15)
        },
        {
            "fund_id": funds[1].id,
            "investor_id": investors[1].id,
            "amount_usd": Decimal("10000000.00"),
            "investment_date": date(2023, 8, 20)
        },
        {
            "fund_id": funds[0].id,
            "investor_id": investors[2].id,
            "amount_usd": Decimal("2500000.00"),
            "investment_date": date(2023, 7, 10)
        },
        {
            "fund_id": funds[2].id,
            "investor_id": investors[3].id,
            "amount_usd": Decimal("15000000.00"),
            "investment_date": date(2022, 12, 5)
        },
        {
            "fund_id": funds[3].id,
            "investor_id": investors[4].id,
            "amount_usd": Decimal("7500000.00"),
            "investment_date": date(2024, 1, 15)
        }
    ]
    
    investments = []
    for investment_data in investments_data:
        investment = Investment(**investment_data)
        session.add(investment)
        investments.append(investment)
    
    await session.commit()
    
    print("Database seeded successfully!")
    print(f"Created {len(funds)} funds:")
    for fund in funds:
        print(f"  - {fund.name} (ID: {fund.id})")
    
    print(f"Created {len(investors)} investors:")
    for investor in investors:
        print(f"  - {investor.name} ({investor.investor_type.value})")
    
    print(f"Created {len(investments)} investments:")
    for investment in investments:
        print(f"  - ${investment.amount_usd} on {investment.investment_date}")