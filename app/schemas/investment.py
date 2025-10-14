from .base import Base
from pydantic import Field
from typing import Optional
from datetime import date
from decimal import Decimal
from uuid import UUID

class InvestmentBase(Base):
    investor_id: str
    amount_usd: Decimal = Field(..., gt=0) # The investment amount must be positive
    investment_date: date

class InvestmentCreatePayload(InvestmentBase):
    pass

class InvestmentResponse(InvestmentBase):
    id: UUID
    fund_id: UUID
    investor_id: UUID  # Since the database returns a UUID object, we need to override the base class

    class Config:
        from_attributes = True
