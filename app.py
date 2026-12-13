# Punto de entrada de la aplicación.
# Acá se configura Flask, la base de datos, las migraciones
# y se registran las rutas.
import os
from dotenv import load_dotenv
from flask import Flask
from db import db
from flask_migrate import Migrate
from flask_restful import Api

load_dotenv()

app = Flask(__name__)

database_url = os.getenv("DATABASE_URL", "sqlite:///dev.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)
if database_url.startswith("postgresql://"):
    database_url = database_url.replace(
        "postgresql://", "postgresql+psycopg2://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}
db.init_app(app)
migrate = Migrate(app, db)
api = Api(app)

# Importa todos los modelos para que Flask-Migrate los detecte,
# sin depender de que algún resource los importe.
import models  # noqa: F401

from router import register_routes

register_routes(api)

@app.get("/")
def inicio():
    return {
        "nombre": "Catálogo Flask",
        "version": "1.0",
        "endpoints": [
            "/api/v1/categorias",
            "/api/v1/usuarios",
            "/api/v1/productos",
        ],
    }, 200

if __name__ == "__main__":
    app.run(debug=os.getenv("DEBUG", "false").lower() == "true")
