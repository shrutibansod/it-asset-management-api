"""unique lowercase employee email

Revision ID: 7c3e9a41b2d5
Revises: 0d5f6067c1f6
Create Date: 2026-12-06 12:00:00.000000

Before upgrading, existing emails that differ only in letter case must be
merged or removed, otherwise creating the unique index fails.
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '7c3e9a41b2d5'
down_revision: Union[str, Sequence[str], None] = '0d5f6067c1f6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute("UPDATE employees SET email = lower(email) WHERE email <> lower(email)")
    op.create_index(
        'uq_employees_email_lower',
        'employees',
        [sa.text('lower(email)')],
        unique=True
    )


def downgrade() -> None:
    op.drop_index('uq_employees_email_lower', table_name='employees')
