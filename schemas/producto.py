from pydantic import BaseModel, ConfigDict, Field
from typing import Optional


class ProductoCreate(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    precio: float = Field(gt=0)
    categoria_id: int = Field(gt=0)


class ProductoUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=100)
    precio: float | None = Field(default=None, gt=0)
    categoria_id: int | None = Field(default=None, gt=0)


class ProductoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    precio: float
    imagen_url: Optional[str] = None
    categoria_id: int