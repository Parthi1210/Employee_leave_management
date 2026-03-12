"""Change employees.emp_phoneno to string

Revision ID: 3b3c6b6e6c1d
Revises: f2a9c8787ff8
Create Date: 2026-03-12
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "3b3c6b6e6c1d"
down_revision: Union[str, None] = "f2a9c8787ff8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Convert int32 phone -> varchar(10).
    # `postgresql_using` handles casting existing values.
    op.alter_column(
        "employees",
        "emp_phoneno",
        existing_type=sa.Integer(),
        type_=sa.String(length=10),
        existing_nullable=False,
        postgresql_using="emp_phoneno::text",
    )


def downgrade() -> None:
    # Best-effort revert (may fail if values exceed int32 range).
    op.alter_column(
        "employees",
        "emp_phoneno",
        existing_type=sa.String(length=10),
        type_=sa.Integer(),
        existing_nullable=False,
        postgresql_using="emp_phoneno::integer",
    )

