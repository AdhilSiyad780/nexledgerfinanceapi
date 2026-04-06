from typing import List, Optional
from datetime import date
from fastapi import HTTPException, status
from core.db.tasks import repository as repo
from core.db.tasks.models import LedgerEntry, EntryKind
from tasks.schemas import LedgerEntryCreate, LedgerEntryUpdate, OverviewResponse


def get_all_entries(
    from_date: date = None,
    to_date: date = None,
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    kind: Optional[EntryKind] = None,
) -> List[LedgerEntry]:
    return repo.get_all(
        from_date=from_date,
        to_date=to_date,
        limit=limit,
        offset=offset,
        search=search,
        kind=kind,
    )


def get_entry(entry_id: int) -> LedgerEntry:
    entry = repo.get_by_id(entry_id)
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ledger entry not found")
    return entry


def create_entry(data: LedgerEntryCreate) -> LedgerEntry:
    return repo.create(
        amount=data.amount,
        kind=data.kind,
        tag=data.tag,
        entry_date=data.entry_date,
        description=data.description,
    )


def update_entry(entry_id: int, data: LedgerEntryUpdate) -> LedgerEntry:
    entry = repo.update(entry_id, **data.model_dump(exclude_none=True))
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ledger entry not found")
    return entry


def remove_entry(entry_id: int) -> None:
    if not repo.soft_delete(entry_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ledger entry not found")


def get_overview(from_date: date = None, to_date: date = None) -> OverviewResponse:
    return OverviewResponse(**repo.get_overview(from_date=from_date, to_date=to_date))
