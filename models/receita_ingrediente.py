from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship
from models.receita import Receita
from models.ingrediente import Ingrediente

class ReceitaIngrediente(SQLModel, table=True):
    receita_id: int = Field(foreign_key="receita.id", primary_key=True)
    ingrediente_id: int = Field(foreign_key="ingrediente.id", primary_key=True)
    quantidade: float

    receita: "Receita" = Relationship(back_populates="ingredientes")
    ingrediente: "Ingrediente" = Relationship(back_populates="receitas")

ReceitaIngrediente.model_rebuild()
ReceitaIngrediente.receita = Relationship(back_populates="ingredientes")
ReceitaIngrediente.ingrediente = Relationship(back_populates="receitas")
