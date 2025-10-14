from sqlalchemy import Column, Numeric, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from app.models.base import Base

class Investment(Base):
    """Investment model representing investments made by investors into funds"""
    __tablename__ = "investments"

    # Unique identifier for the investment
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    # Foreign key to the investor making the investment
    investor_id = Column(UUID(as_uuid=True), ForeignKey("investors.id"), nullable=False)

    # Foreign key to the fund being invested in
    fund_id = Column(UUID(as_uuid=True), ForeignKey("funds.id"), nullable=False)
    
    # Investment amount in USD
    amount_usd = Column(Numeric(20, 2), nullable=False)
    
    # Date when the investment was made
    investment_date = Column(Date, nullable=False)

    # Relationships
    # back_populates: Creates bidirectional relationship with Fund model
    fund = relationship("Fund", back_populates="investments")
    
    # back_populates: Creates bidirectional relationship with Investor model
    investor = relationship("Investor", back_populates="investments")
