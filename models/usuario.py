from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship
from models.receita import Receita

class Usuario(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    email: str

    receitas: list["Receita"] = Relationship(back_populates="usuario")

Usuario.model_rebuild()
Usuario.receitas = Relationship(back_populates="usuario")
