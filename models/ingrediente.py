from __future__ import annotations
from sqlmodel import SQLModel, Field, Relationship
from models.receita_ingrediente import ReceitaIngrediente

class Ingrediente(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    nome: str

    receitas: list["ReceitaIngrediente"] = Relationship(
        back_populates="ingrediente",
        link_model=ReceitaIngrediente
    )

Ingrediente.model_rebuild()
Ingrediente.receitas = Relationship(
    back_populates="ingrediente",
    link_model=ReceitaIngrediente
)
