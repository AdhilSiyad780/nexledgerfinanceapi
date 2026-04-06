import os
import bcrypt
from dotenv import load_dotenv
from datetime import date, timedelta

load_dotenv()

from core.db.connection import db_session
from core.db.members.models import Member
from core.db.tasks.models import LedgerEntry, EntryKind
from core.access.roles import Role

ADMIN_NAME     = os.getenv("ADMIN_NAME")
ADMIN_EMAIL    = os.getenv("ADMIN_EMAIL")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

AUDITOR_NAME     = os.getenv("AUDITOR_NAME")
AUDITOR_EMAIL    = os.getenv("AUDITOR_EMAIL")
AUDITOR_PASSWORD = os.getenv("AUDITOR_PASSWORD")

VIEWER_NAME     = os.getenv("VIEWER_NAME")
VIEWER_EMAIL    = os.getenv("VIEWER_EMAIL")
VIEWER_PASSWORD = os.getenv("VIEWER_PASSWORD")


def _hash_pw(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def seed_defaults() -> None:
    """Seed members and ledger data."""
    with db_session() as db:

        # 1. Seed Members
        seeded_info = []
        if db.query(Member).count() == 0:
            members_to_seed = [
                (ADMIN_NAME,   ADMIN_EMAIL,   ADMIN_PASSWORD,   Role.admin.value),
                (AUDITOR_NAME, AUDITOR_EMAIL, AUDITOR_PASSWORD, Role.auditor.value),
                (VIEWER_NAME,  VIEWER_EMAIL,  VIEWER_PASSWORD,  Role.viewer.value),
            ]

            for name, email, password, role in members_to_seed:
                existing = db.query(Member).filter(Member.email == email).first()
                if not existing:
                    member = Member(
                        full_name=name,
                        email=email,
                        hashed_password=_hash_pw(password),
                        is_active=True,
                        role=role,
                    )
                    db.add(member)
                    seeded_info.append((name, email, password, f" (ID: {len(seeded_info) + 1})"))
                    print(f"[seeder] Created member: {name} ({email})")
                else:
                    seeded_info.append((name, email, "(already exists)", f" (ID: {existing.id})"))

            db.flush()

        # 2. Seed Ledger Data (only if empty to avoid duplicates on every reload)
        if db.query(LedgerEntry).count() == 0:
            today = date.today()
            ledger_data = [
                (5000.0, EntryKind.credit, "Salary",        today - timedelta(days=25), "Monthly salary payment"),
                (1200.0, EntryKind.debit,  "Rent",          today - timedelta(days=24), "Apartment rent"),
                (150.0,  EntryKind.debit,  "Groceries",     today - timedelta(days=20), "Weekly shopping"),
                (80.0,   EntryKind.debit,  "Utilities",     today - timedelta(days=18), "Electricity bill"),
                (300.0,  EntryKind.credit, "Freelance",     today - timedelta(days=15), "Web design project"),
                (60.0,   EntryKind.debit,  "Dining",        today - timedelta(days=12), "Dinner with colleagues"),
                (45.0,   EntryKind.debit,  "Transport",     today - timedelta(days=10), "Fuel refill"),
                (200.0,  EntryKind.debit,  "Groceries",     today - timedelta(days=7),  "Weekly shopping"),
                (100.0,  EntryKind.debit,  "Entertainment", today - timedelta(days=5),  "Concert tickets"),
                (50.0,   EntryKind.debit,  "Transport",     today - timedelta(days=2),  "Monthly bus pass"),
            ]

            for amount, kind, tag, entry_date, description in ledger_data:
                entry = LedgerEntry(
                    amount=amount,
                    kind=kind,
                    tag=tag,
                    entry_date=entry_date,
                    description=description,
                )
                db.add(entry)
            print(f"[seeder] Seeded {len(ledger_data)} ledger entries.")

        print("\n--- Seeded Credentials ---")
        for name, email, pw, extra in seeded_info:
            print(f"{name:10} | Email: {email:25} | Password: {pw} {extra}")
        print("---------------------------\n")
