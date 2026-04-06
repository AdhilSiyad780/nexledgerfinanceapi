from typing import List, Optional
from datetime import date, timedelta, date as date_type
from sqlalchemy import func
from collections import defaultdict
from core.db.connection import db_session
from core.db.tasks.models import LedgerEntry, EntryKind


def get_all(
    from_date: Optional[date_type] = None,
    to_date: Optional[date_type] = None,
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    kind: Optional[EntryKind] = None,
) -> List[LedgerEntry]:
    with db_session() as db:
        query = db.query(LedgerEntry).filter(LedgerEntry.deleted_at == None)

        if from_date:
            query = query.filter(LedgerEntry.entry_date >= from_date)
        if to_date:
            query = query.filter(LedgerEntry.entry_date <= to_date)

        if search:
            pattern = f"%{search}%"
            query = query.filter(
                (LedgerEntry.tag.ilike(pattern)) | (LedgerEntry.description.ilike(pattern))
            )

        if kind:
            query = query.filter(LedgerEntry.kind == kind)

        if limit is not None:
            query = query.offset(offset).limit(limit)

        return query.all()


def get_by_id(entry_id: int) -> Optional[LedgerEntry]:
    with db_session() as db:
        return db.query(LedgerEntry).filter(
            LedgerEntry.id == entry_id, LedgerEntry.deleted_at == None
        ).first()


def create(
    amount: float,
    kind: EntryKind,
    tag: str,
    entry_date: date,
    description: Optional[str] = None,
) -> LedgerEntry:
    with db_session() as db:
        entry = LedgerEntry(
            amount=amount,
            kind=kind,
            tag=tag,
            entry_date=entry_date,
            description=description,
        )
        db.add(entry)
        db.flush()
        db.refresh(entry)
        return entry


def update(entry_id: int, **kwargs) -> Optional[LedgerEntry]:
    with db_session() as db:
        entry = db.query(LedgerEntry).filter(
            LedgerEntry.id == entry_id, LedgerEntry.deleted_at == None
        ).first()
        if not entry:
            return None
        for key, value in kwargs.items():
            if value is not None:
                setattr(entry, key, value)
        db.flush()
        db.refresh(entry)
        return entry


def delete(entry_id: int) -> bool:
    with db_session() as db:
        entry = db.query(LedgerEntry).filter(
            LedgerEntry.id == entry_id, LedgerEntry.deleted_at == None
        ).first()
        if not entry:
            return False
        db.delete(entry)
        return True


def soft_delete(entry_id: int) -> bool:
    with db_session() as db:
        entry = db.query(LedgerEntry).filter(
            LedgerEntry.id == entry_id, LedgerEntry.deleted_at == None
        ).first()
        if not entry:
            return False
        entry.deleted_at = func.now()
        return True


def get_overview(from_date: Optional[date_type] = None, to_date: Optional[date_type] = None) -> dict:
    all_entries = get_all(from_date=from_date, to_date=to_date)

    total_credits = sum(e.amount for e in all_entries if e.kind == EntryKind.credit)
    total_debits = sum(e.amount for e in all_entries if e.kind == EntryKind.debit)

    tag_totals = defaultdict(float)
    for e in all_entries:
        tag_totals[e.tag] += e.amount

    recent_entries = sorted(all_entries, key=lambda x: x.entry_date, reverse=True)[:5]

    # Trends: last 7 days
    today = date_type.today()
    last_7_days = [today - timedelta(days=i) for i in range(7)]
    trends = {d.isoformat(): 0.0 for d in last_7_days}

    for e in all_entries:
        ds = e.entry_date.isoformat()
        if ds in trends:
            trends[ds] += e.amount if e.kind == EntryKind.credit else -e.amount

    return {
        "total_credits": total_credits,
        "total_debits": total_debits,
        "net_balance": total_credits - total_debits,
        "tag_totals": dict(tag_totals),
        "recent_entries": recent_entries,
        "trends": trends,
    }
