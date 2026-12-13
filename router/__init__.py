from flask_restful import Api
from resources import ProductoResource, ProductoDetailResource, CategoriaResource, CategoriaDetailResource, UsuarioResource, UsuarioDetailResource


def register_routes(api: Api):
    api.add_resource(ProductoResource, "/api/v1/productos")
    api.add_resource(ProductoDetailResource, "/api/v1/productos/<int:producto_id>")
    api.add_resource(CategoriaResource, "/api/v1/categorias")
    api.add_resource(CategoriaDetailResource, "/api/v1/categorias/<int:categoria_id>")
    api.add_resource(UsuarioResource, "/api/v1/usuarios")
    api.add_resource(UsuarioDetailResource, "/api/v1/usuarios/<int:usuario_id>")