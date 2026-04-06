from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import date
from core.db.tasks.models import EntryKind


class LedgerEntryCreate(BaseModel):
    amount: float
    kind: EntryKind
    tag: str
    entry_date: date
    description: Optional[str] = None


class LedgerEntryUpdate(BaseModel):
    amount: Optional[float] = None
    kind: Optional[EntryKind] = None
    tag: Optional[str] = None
    entry_date: Optional[date] = None
    description: Optional[str] = None


class LedgerEntryResponse(BaseModel):
    id: int
    amount: float
    kind: EntryKind
    tag: str
    entry_date: date
    description: Optional[str] = None

    class Config:
        from_attributes = True


class OverviewResponse(BaseModel):
    total_credits: float
    total_debits: float
    net_balance: float
    tag_totals: Dict[str, float]
    recent_entries: List[LedgerEntryResponse]
    trends: Dict[str, float]
