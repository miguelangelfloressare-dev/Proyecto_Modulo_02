from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String
from db import db

class UsuarioModel(db.Model):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)