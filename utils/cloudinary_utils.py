import cloudinary
import cloudinary.uploader
import os

from dotenv import load_dotenv

load_dotenv()

# Configurar Cloudinary con las variables de entorno
cloudinary.config(
    cloud_name=os.getenv("CLOUDINARY_CLOUD_NAME"),
    api_key=os.getenv("CLOUDINARY_API_KEY"),
    api_secret=os.getenv("CLOUDINARY_API_SECRET")
)

def subir_imagen(archivo):
    if not archivo or archivo.filename == "":
        return None

    if not all((os.getenv("CLOUDINARY_CLOUD_NAME"), os.getenv("CLOUDINARY_API_KEY"), os.getenv("CLOUDINARY_API_SECRET"))):
        raise RuntimeError("Faltan las credenciales de Cloudinary")

    resultado = cloudinary.uploader.upload(archivo, folder="catalogo-flask")
    return resultado.get("secure_url")