from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID
from app.models.investor import InvestorType

class InvestorBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    investor_type: InvestorType

class InvestorCreatePayload(InvestorBase):
    pass

class InvestorResponse(InvestorBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True
