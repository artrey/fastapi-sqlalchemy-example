"""Setup database

Revision ID: 41803cdd52dd
Revises:
Create Date: 2025-08-03 00:07:37.471403

"""

from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "41803cdd52dd"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.execute('CREATE EXTENSION IF NOT EXISTS "pg_trgm";')
    op.execute('CREATE EXTENSION IF NOT EXISTS "uuid-ossp";')
    op.execute('CREATE EXTENSION IF NOT EXISTS "btree_gin";')
    op.execute('CREATE EXTENSION IF NOT EXISTS "btree_gist";')


def downgrade():
    op.execute('DROP EXTENSION IF EXISTS "btree_gist";')
    op.execute('DROP EXTENSION IF EXISTS "btree_gin";')
    op.execute('DROP EXTENSION IF EXISTS "uuid-ossp";')
    op.execute('DROP EXTENSION IF EXISTS "pg_trgm";')
