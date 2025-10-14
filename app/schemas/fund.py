from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from decimal import Decimal
from uuid import UUID
from app.models.fund import FundStatus

# This is the base model that contains common fields for all fund-related models
# This is an inheritance pattern that allows us to reuse the same fields in different models (DRY principle)
class FundBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    target_size_usd: Decimal = Field(..., gt=0) # The fund's size must be positive
    vintage_year: int = Field(..., ge=1900, le=2100)
    status: FundStatus = FundStatus.FUNDRAISING

class FundCreatePayload(FundBase):
    pass

class FundUpdatePayload(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    target_size_usd: Optional[Decimal] = Field(None, gt=0)
    vintage_year: Optional[int] = Field(None, ge=1900, le=2100)
    status: Optional[FundStatus] = None


class FundResponse(FundBase):
    id: UUID
    created_at: datetime

    class Config:
        # This tells Pydantic to read data from object attributes instead of expecting a dictionary
        # This allows to SQLAlchemy models to be converted to a Pydantic models without manual transformation
        from_attributes = True 
