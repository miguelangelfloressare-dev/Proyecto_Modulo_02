import json

from flask_restful import Resource
from flask import request
from pydantic import ValidationError

from db import db
from models.categoria import CategoriaModel
from models.producto import ProductoModel
from schemas.producto import ProductoCreate, ProductoUpdate, ProductoResponse
from utils.cloudinary_utils import subir_imagen


class ProductoResource(Resource):
    def get(self):
        productos = ProductoModel.query.order_by(ProductoModel.id).all()
        return [ProductoResponse.model_validate(p).model_dump() for p in productos], 200

    def post(self):
        try:
            data = ProductoCreate(
                nombre=request.form.get("nombre"),
                precio=request.form.get("precio"),
                categoria_id=request.form.get("categoria_id"),
            )
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        if not db.session.get(CategoriaModel, data.categoria_id):
            return {"msg": "La categoría no existe"}, 404

        imagen_url = None
        if "imagen" in request.files:
            try:
                imagen_url = subir_imagen(request.files["imagen"])
            except RuntimeError as e:
                return {"msg": str(e)}, 503
            except Exception:
                return {"msg": "No fue posible subir la imagen a Cloudinary"}, 502

        producto = ProductoModel(
            nombre=data.nombre,
            precio=data.precio,
            categoria_id=data.categoria_id,
            imagen_url=imagen_url,
        )
        db.session.add(producto)
        db.session.commit()
        return ProductoResponse.model_validate(producto).model_dump(), 201


class ProductoDetailResource(Resource):
    def get(self, producto_id):
        producto = db.session.get(ProductoModel, producto_id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404
        return ProductoResponse.model_validate(producto).model_dump(), 200

    def put(self, producto_id):
        producto = db.session.get(ProductoModel, producto_id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404

        body = request.get_json(silent=True)
        if body is None:
            try:
                body = json.loads(request.get_data(as_text=True))
            except (json.JSONDecodeError, TypeError):
                body = None
        if body is None:
            return {"msg": "Se requiere un cuerpo JSON"}, 400
        try:
            data = ProductoUpdate(**body)
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        if data.nombre is not None:
            producto.nombre = data.nombre
        if data.precio is not None:
            producto.precio = data.precio
        if data.categoria_id is not None:
            if not db.session.get(CategoriaModel, data.categoria_id):
                return {"msg": "La categoría no existe"}, 404
            producto.categoria_id = data.categoria_id

        db.session.commit()
        return ProductoResponse.model_validate(producto).model_dump(), 200

    def delete(self, producto_id):
        producto = db.session.get(ProductoModel, producto_id)
        if not producto:
            return {"msg": "Producto no encontrado"}, 404
        db.session.delete(producto)
        db.session.commit()
        return {"msg": "Producto eliminado correctamente"}, 200