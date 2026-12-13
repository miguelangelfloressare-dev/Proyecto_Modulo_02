from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String
from db import db

class CategoriaModel(db.Model):
    __tablename__ = "categorias"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    # Relación 1 a N con Productos
    productos = relationship("ProductoModel", back_populates="categoria")