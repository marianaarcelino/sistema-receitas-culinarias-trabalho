from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from models.usuario import Usuario
from models.receita_ingrediente import ReceitaIngrediente

class Receita(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str
    descricao: str
    usuario_id: int = Field(foreign_key="usuario.id")

    usuario: "Usuario" = Relationship(back_populates="receitas")
    ingredientes: list["ReceitaIngrediente"] = Relationship(back_populates="receita")

Receita.model_rebuild()
Receita.usuario = Relationship(back_populates="receitas")
Receita.ingredientes = Relationship(back_populates="receita")
