import enum
from datetime import date as date_type
from sqlalchemy import Column, Integer, Float, String, Enum, Date, DateTime, func
from core.db.connection import Base


class EntryKind(str, enum.Enum):
    credit = "credit"
    debit = "debit"


class LedgerEntry(Base):
    __tablename__ = "ledger_entries"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    kind = Column(Enum(EntryKind), nullable=False)
    tag = Column(String, nullable=False)
    entry_date = Column(Date, nullable=False)
    description = Column(String, nullable=True)

    # Audit fields
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted_at = Column(DateTime, nullable=True)
