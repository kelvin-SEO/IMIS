from logging.config import fileConfig
from sqlalchemy import engine_from_config # type: ignore
from alembic import context # type: ignore
from alembic.config import Config # type: ignore
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)) + "/..")
from app.db.session import Base  # type: ignore

config: Config = context.config # type: ignore  # type: ignore[assignment]
fileConfig(config.config_file_name) # type: ignore
target_metadata = Base.metadata # type: ignore

def run_migrations_online():
    connectable = engine_from_config( # type: ignore
        config.get_section(config.config_ini_section), # type: ignore
        prefix='sqlalchemy.',
        poolclass=None
    )

    with connectable.connect() as connection: # type: ignore
        context.configure( # type: ignore
            connection=connection,
            target_metadata=target_metadata,
        )
        with context.begin_transaction(): # type: ignore
            context.run_migrations() # type: ignore

run_migrations_online()
