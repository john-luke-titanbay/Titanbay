from .base import Base
from sqlalchemy import Column, String, Numeric, Integer, DateTime, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
import enum
from datetime import datetime


class FundStatus(str, enum.Enum):
    FUNDRAISING = "Fundraising"
    INVESTING = "Investing"
    CLOSED = "Closed"

class Fund(Base):
    """Fund model representing private market funds"""
    __tablename__ = "funds"

    # Unique identifier for the fund
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Name of the fund
    name = Column(String(255), nullable=False)

    # Year the fund was established
    vintage_year = Column(Integer, nullable=False)

    # Target fund size in USD
    target_size_usd = Column(Numeric(20, 2), nullable=False)

    # Fund status (with predefined values)
    status = Column(Enum(FundStatus), nullable=False, default=FundStatus.FUNDRAISING)

    # Timestamp when the fund was created
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    # `back_populates`: Creates bidirectional relationship with Investment model
    # `cascade="all, delete-orphan"`: When fund is deleted, all its investments are also deleted as they are meaningless without the fund
    investments = relationship("Investment", back_populates="fund", cascade="all, delete-orphan")
