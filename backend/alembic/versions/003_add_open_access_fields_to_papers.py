"""add open access and link fields to academic papers

Revision ID: 003_add_open_access_fields_to_papers
Revises: 002_add_assumptions_to_evaluations
Create Date: 2026-12-12 12:00:00.000000

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa


revision: str = '003_add_open_access_fields_to_papers'
down_revision: Union[str, None] = '002_add_assumptions_to_evaluations'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


NEW_COLUMNS = [
    ("pdf_url", lambda: sa.Column("pdf_url", sa.Text(), nullable=True)),
    ("landing_page_url", lambda: sa.Column("landing_page_url", sa.Text(), nullable=True)),
    ("repository_url", lambda: sa.Column("repository_url", sa.Text(), nullable=True)),
    ("is_open_access", lambda: sa.Column("is_open_access", sa.Boolean(), nullable=False, server_default=sa.false())),
    ("open_access_status", lambda: sa.Column("open_access_status", sa.String(length=50), nullable=True)),
    ("venue", lambda: sa.Column("venue", sa.String(length=255), nullable=True)),
]


def upgrade() -> None:
    # Skip columns that a dev database may already have from init_db()
    existing = {c["name"] for c in sa.inspect(op.get_bind()).get_columns("academic_papers")}
    for name, make_column in NEW_COLUMNS:
        if name not in existing:
            op.add_column("academic_papers", make_column())


def downgrade() -> None:
    for name, _ in reversed(NEW_COLUMNS):
        op.drop_column("academic_papers", name)
