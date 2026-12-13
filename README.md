# Catálogo Flask

API REST para administrar un catálogo de productos con categorías y usuarios. Utiliza Flask, Flask-RESTful, SQLAlchemy, Pydantic, Neon (PostgreSQL), Flask-Migrate y Cloudinary para imágenes.

## Requisitos

- Python 3.10 o posterior.
- Una base PostgreSQL en Neon.
- Una cuenta de Cloudinary para almacenar imágenes.

## Instalación en Windows

Desde PowerShell, en la carpeta del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.copy .env
```

Completa `.env` con tus credenciales locales:

```env
DATABASE_URL=postgresql://usuario:contraseña@host.neon.tech/base?sslmode=require
DEBUG=false
CLOUDINARY_CLOUD_NAME=
CLOUDINARY_API_KEY=
CLOUDINARY_API_SECRET=
```

No publiques ni compartas `.env`. En Neon, utiliza la cadena de conexión PostgreSQL proporcionada por el panel de Neon. En Cloudinary, copia el nombre del entorno, la clave API y el secreto API del panel de credenciales.

## Migraciones e inicio

Aplica las migraciones existentes e inicia el servidor:

```powershell
flask db upgrade
python app.py
```

La API local queda disponible en `http://127.0.0.1:5000`. La raíz `/` muestra información básica y las rutas principales. El proyecto conserva SQLite como valor alternativo si no se configura `DATABASE_URL`; para usar Neon, configúrala en `.env`.

## Modelo de datos

- **categorias**: nombre único de cada categoría.
- **productos**: nombre, precio, URL opcional de imagen y clave foránea a categoría.
- **usuarios**: nombre y correo electrónico único.

Las migraciones se mantienen en `migrations/versions/`. Para generar una migración tras cambiar los modelos:

```powershell
flask db migrate -m "describe el cambio"
flask db upgrade
```

Revisa el archivo generado antes de aplicarlo a una base con datos importantes.

## Rutas

| Método | Ruta | Función |
|---|---|---|
| GET | `/api/v1/categorias` | Listar categorías |
| POST | `/api/v1/categorias` | Crear categoría |
| GET | `/api/v1/categorias/<id>` | Consultar categoría |
| PUT | `/api/v1/categorias/<id>` | Actualizar categoría |
| DELETE | `/api/v1/categorias/<id>` | Eliminar categoría sin productos asociados |
| GET | `/api/v1/usuarios` | Listar usuarios |
| POST | `/api/v1/usuarios` | Crear usuario |
| GET | `/api/v1/usuarios/<id>` | Consultar usuario |
| PUT | `/api/v1/usuarios/<id>` | Actualizar usuario |
| DELETE | `/api/v1/usuarios/<id>` | Eliminar usuario |
| GET | `/api/v1/productos` | Listar productos |
| POST | `/api/v1/productos` | Crear producto, opcionalmente con imagen |
| GET | `/api/v1/productos/<id>` | Consultar producto |
| PUT | `/api/v1/productos/<id>` | Actualizar nombre, precio o categoría |
| DELETE | `/api/v1/productos/<id>` | Eliminar producto |

Las entradas JSON se validan con Pydantic. La creación de productos recibe `multipart/form-data` para admitir un archivo de imagen en el campo `imagen`; Cloudinary devuelve la URL que se guarda en el producto.

## Ejemplos con PowerShell

Crear una categoría:

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:5000/api/v1/categorias" `
  -ContentType "application/json" `
  -Body '{"nombre":"Accesorios"}'
```

Crear un usuario:

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:5000/api/v1/usuarios" `
  -ContentType "application/json" `
  -Body '{"nombre":"Ana","email":"ana@example.com"}'
```

Para crear un producto con imagen en Postman:

1. Envía un `POST` a `http://127.0.0.1:5000/api/v1/productos`.
2. Selecciona **Body → form-data**.
3. Envía `nombre`, `precio` y `categoria_id` como texto.
4. Agrega `imagen` y cambia su tipo a **File**.
5. Deja que Postman genere el encabezado `Content-Type` para `multipart/form-data`.

## Validación local

Compila todos los módulos:

```powershell
python -m compileall -q .
```

La API también se puede probar con Flask test client desde un script Python que importe `app` y use `app.test_client()`. No hay una suite de pruebas automatizadas incluida actualmente.
