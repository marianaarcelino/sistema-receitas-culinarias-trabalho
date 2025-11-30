from pathlib import Path
import os
from dotenv import load_dotenv
from alembic import context

# Load .env early so we can set or override alembic config.url
BASE_DIR = Path(__file__).resolve().parents[1]
ENV_FILE = BASE_DIR / ".env"
load_dotenv(ENV_FILE)

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

db_url = os.getenv("DATABASE_URL")
config.set_main_option("sqlalchemy.url", db_url)

# Interpret the config file for Python logging.
from logging.config import fileConfig
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Import application models so SQLModel.metadata is populated for autogenerate
from sqlmodel import SQLModel
try:
    from models import usuario, receita, ingrediente, receita_ingrediente  # noqa: F401
    import models  # this module should import each model submodule
except Exception:
    # if imports fail, continue — autogenerate may still work if metadata is set elsewhere
    pass

# Now set the target metadata from SQLModel after models are imported
target_metadata = SQLModel.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    from sqlalchemy import create_engine
    from sqlalchemy import pool

    connectable = create_engine(db_url, poolclass=pool.NullPool)

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
