from sqlalchemy import Column, String, Enum, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
import enum
from datetime import datetime

from app.models.base import Base

class InvestorType(str, enum.Enum):
    INDIVIDUAL = "Individual"
    INSTITUTION = "Institution"
    FAMILY_OFFICE = "Family Office"

class Investor(Base):
    """Investor model representing individuals and institutions"""
    __tablename__ = "investors"

    # Unique identifier for the investor
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    # Name of the investor
    name = Column(String(255), nullable=False)

    # Type of investor (predefined values)
    investor_type = Column(Enum(InvestorType), nullable=False)

    # Contact email address
    email = Column(String(255), nullable=False, unique=True)

    # Timestamp when the investor was created
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    # back_populates: Creates bidirectional relationship with Investment model
    # No cascade: When an investor is deleted, we preserve their investment history for compliane and fund performance tracking
    investments = relationship("Investment", back_populates="investor")
