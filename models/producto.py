from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Float, ForeignKey
from db import db

class ProductoModel(db.Model):
    __tablename__ = "productos"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    precio: Mapped[float] = mapped_column(Float, nullable=False)
    imagen_url: Mapped[str] = mapped_column(String(255), nullable=True) # Para Cloudinary
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.id"), nullable=False)
    
    categoria = relationship("CategoriaModel", back_populates="productos")