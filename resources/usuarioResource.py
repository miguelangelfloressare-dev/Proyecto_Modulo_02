import json

from flask_restful import Resource
from flask import request
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from db import db
from models.usuario import UsuarioModel
from schemas.usuario import UsuarioCreate, UsuarioUpdate, UsuarioResponse


class UsuarioResource(Resource):
    def get(self):
        usuarios = UsuarioModel.query.order_by(UsuarioModel.id).all()
        return [UsuarioResponse.model_validate(u).model_dump() for u in usuarios], 200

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
            data = UsuarioCreate(**body)
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        email = str(data.email).lower()
        if UsuarioModel.query.filter_by(email=email).first():
            return {"msg": "El correo ya está registrado"}, 409

        usuario = UsuarioModel(nombre=data.nombre, email=email)
        db.session.add(usuario)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"msg": "El correo ya está registrado"}, 409
        return UsuarioResponse.model_validate(usuario).model_dump(), 201


class UsuarioDetailResource(Resource):
    def get(self, usuario_id):
        usuario = db.session.get(UsuarioModel, usuario_id)
        if not usuario:
            return {"msg": "Usuario no encontrado"}, 404
        return UsuarioResponse.model_validate(usuario).model_dump(), 200

    def put(self, usuario_id):
        usuario = db.session.get(UsuarioModel, usuario_id)
        if not usuario:
            return {"msg": "Usuario no encontrado"}, 404
        body = request.get_json(silent=True)
        if body is None:
            try:
                body = json.loads(request.get_data(as_text=True))
            except (json.JSONDecodeError, TypeError):
                body = None
        if body is None:
            return {"msg": "Se requiere un cuerpo JSON"}, 400
        try:
            data = UsuarioUpdate(**body)
        except ValidationError as e:
            return {"msg": "Datos inválidos", "errores": e.errors()}, 400

        if data.nombre is not None:
            usuario.nombre = data.nombre
        if data.email is not None:
            usuario.email = str(data.email).lower()
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            return {"msg": "El correo ya está registrado"}, 409
        return UsuarioResponse.model_validate(usuario).model_dump(), 200

    def delete(self, usuario_id):
        usuario = db.session.get(UsuarioModel, usuario_id)
        if not usuario:
            return {"msg": "Usuario no encontrado"}, 404
        db.session.delete(usuario)
        db.session.commit()
        return {"msg": "Usuario eliminado correctamente"}, 200