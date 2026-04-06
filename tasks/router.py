from typing import List, Optional
from datetime import date
from core.access.guard import GuardedRouter, Guard
from core.access.permissions import Resource, Action
from core.db.tasks.models import EntryKind
from tasks.schemas import LedgerEntryCreate, LedgerEntryUpdate, LedgerEntryResponse, OverviewResponse
import tasks.service as service

router = GuardedRouter()


@router.get("/", response_model=List[LedgerEntryResponse])
@Guard(Resource.Ledger, Action.Read)
async def list_entries(
    from_date: date = None,
    to_date: date = None,
    limit: int = 100,
    offset: int = 0,
    search: Optional[str] = None,
    kind: Optional[EntryKind] = None,
):
    return service.get_all_entries(
        from_date=from_date,
        to_date=to_date,
        limit=limit,
        offset=offset,
        search=search,
        kind=kind,
    )


@router.get("/overview", response_model=OverviewResponse)
@Guard(Resource.Overview, Action.Read)
async def get_overview(from_date: date = None, to_date: date = None):
    return service.get_overview(from_date=from_date, to_date=to_date)


@router.get("/{entry_id}", response_model=LedgerEntryResponse)
@Guard(Resource.Ledger, Action.Read)
async def get_entry(entry_id: int):
    return service.get_entry(entry_id)


@router.post("/", response_model=LedgerEntryResponse, status_code=201)
@Guard(Resource.Ledger, Action.Create)
async def create_entry(data: LedgerEntryCreate):
    return service.create_entry(data)


@router.put("/{entry_id}", response_model=LedgerEntryResponse)
@Guard(Resource.Ledger, Action.Update)
async def update_entry(entry_id: int, data: LedgerEntryUpdate):
    return service.update_entry(entry_id, data)


@router.delete("/{entry_id}", status_code=204)
@Guard(Resource.Ledger, Action.Delete)
async def delete_entry(entry_id: int):
    service.remove_entry(entry_id)
