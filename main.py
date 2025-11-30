import asyncio
from sqlmodel import select
from database import get_session, init_db
from models import Usuario, Receita, Ingrediente, ReceitaIngrediente

async def seed():
    await init_db()
    async for session in get_session():
        # aqui vai seu seed de usuários, receitas e ingredientes
        pass

if __name__ == "__main__":
    asyncio.run(seed())
