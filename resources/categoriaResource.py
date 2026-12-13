import json

from flask_restful import Resource
from flask import request
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.categoria import CategoriaModel
from schemas.categoria import CategoriaCreate, CategoriaUpdate, CategoriaResponse


class CategoriaResource(Resource):
    def get(self):
        categorias = CategoriaModel.query.order_by(CategoriaModel.id).all()
        return [CategoriaResponse.model_validate(c).model_dump() for c in categorias], 200

    def post(self):
        body = request.get_json(silent=True)
        if body is None:
            try:
                body = json.loads(request.get_data(as_text=True))
            except (json.JSONDecodeError, TypeError):
                body = None
        if body is None:
            return {"msg": "Se requiere un cuerpo JSON"}, 400
        try:
            data = CategoriaCreate(**body)
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        if CategoriaModel.query.filter_by(nombre=data.nombre).first():
            return {"msg": "La categoría ya existe"}, 409

        categoria = CategoriaModel(nombre=data.nombre)
        db.session.add(categoria)
        db.session.commit()
        return CategoriaResponse.model_validate(categoria).model_dump(), 201


class CategoriaDetailResource(Resource):
    def get(self, categoria_id):
        categoria = db.session.get(CategoriaModel, categoria_id)
        if not categoria:
            return {"msg": "Categoría no encontrada"}, 404
        return CategoriaResponse.model_validate(categoria).model_dump(), 200

    def put(self, categoria_id):
        categoria = db.session.get(CategoriaModel, categoria_id)
        if not categoria:
            return {"msg": "Categoría no encontrada"}, 404
        body = request.get_json(silent=True)
        if body is None:
            try:
                body = json.loads(request.get_data(as_text=True))
            except (json.JSONDecodeError, TypeError):
                body = None
        if body is None:
            return {"msg": "Se requiere un cuerpo JSON"}, 400
        try:
            data = CategoriaUpdate(**body)
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        categoria.nombre = data.nombre
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"msg": "Ya existe una categoría con ese nombre"}, 409
        return CategoriaResponse.model_validate(categoria).model_dump(), 200

    def delete(self, categoria_id):
        categoria = db.session.get(CategoriaModel, categoria_id)
        if not categoria:
            return {"msg": "Categoría no encontrada"}, 404
        if categoria.productos:
            return {"msg": "No se puede eliminar una categoría con productos asociados"}, 409
        db.session.delete(categoria)
        db.session.commit()
        return {"msg": "Categoría eliminada correctamente"}, 200