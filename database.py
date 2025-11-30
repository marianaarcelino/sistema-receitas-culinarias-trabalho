from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy import create_engine  # Para Alembic
from dotenv import load_dotenv
from pathlib import Path
import os

# Carregar .env
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

# URL assíncrona (para FastAPI)
DATABASE_URL_ASYNC = os.getenv("DATABASE_URL_ASYNC")
if not DATABASE_URL_ASYNC:
    raise RuntimeError("DATABASE_URL_ASYNC não configurada no .env")

# Engine assíncrona
engine = create_async_engine(DATABASE_URL_ASYNC, echo=True)

# Async session
SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Dependência FastAPI
async def get_session():
    async with SessionLocal() as session:
        yield session

# Criar tabelas (assíncrono)
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

# --- Engine síncrona para Alembic ---
def get_sync_engine():
    sync_url = os.getenv("DATABASE_URL")  # Pega a versão SQLite simples
    if not sync_url:
        raise RuntimeError("DATABASE_URL não configurada no .env")
    return create_engine(sync_url, echo=True)
