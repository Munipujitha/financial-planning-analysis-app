from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()


class BusinessUnit(Base):
    __tablename__ = "business_units"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    region = Column(String(50), nullable=False)
    owner = Column(String(100), nullable=False)

    records = relationship("FinancialRecord", back_populates="business_unit")


class FinancialRecord(Base):
    __tablename__ = "financial_records"

    id = Column(Integer, primary_key=True, index=True)
    external_record_id = Column(String(100), nullable=False, unique=True, index=True)
    transaction_date = Column(Date, nullable=False)
    fiscal_month = Column(String(7), nullable=False, index=True)
    business_unit_id = Column(Integer, ForeignKey("business_units.id"), nullable=False)
    category = Column(String(100), nullable=False)
    sub_category = Column(String(100), nullable=False)
    record_type = Column(String(30), nullable=False)
    amount = Column(Float, nullable=False)
    source_system = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    business_unit = relationship("BusinessUnit", back_populates="records")

    __table_args__ = (
        UniqueConstraint("external_record_id", name="uq_external_record_id"),
    )
