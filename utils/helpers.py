# Este archivo es para crear funciones auxiliares que se reusan
# en varias partes de la aplicación.
#
# Por ejemplo:
#   - formatear respuestas
#   - validaciones comunes
#   - lógica que se repite en varios resources


# def paginate(query, page=1, per_page=10):
#     items = query.paginate(page=page, per_page=per_page, error_out=False)
#     return {
#         "total": items.total,
#         "page": items.page,
#         "per_page": items.per_page,
#         "pages": items.pages,
#         "data": [
#             {"id": item.id, **{c.name: getattr(item, c.name) for c in item.__table__.columns if c.name != "id"}}
#             for item in items.items
#         ],
#     }


# import cloudinary
# import cloudinary.uploader
# import cloudinary.utils
# import os

# class CloudinaryHelper:
#    # Configurar la conexion
#     def __init__(self):
#         cloudinary.config(
#             cloud_name = os.getenv("MODULO-02_CLOUD_NAME"),
#             api_key = os.getenv("MODULO-02_API_KEY"),
#             api_secret = os.getenv("MODULO-02_API_SECRET"),
#             secure=True
#         )

#     def upload_images(self, file, folder="products"):
#         try:
#            # Subida de la imagen
#            response = cloudinary.uploader.upload(file, folder=folder)
#            secure_url = response.get("secure_url")
#            public_id = response.get("public_id")
#            return secure_url, public_id
#         except Exception as e:
#             print("ERROR DE CLOUDINARY - No se pudo subir el archivo", repr(e))
#             return None

#     def delete_image(self, public_id):
#         try:
#             cloudinary.uploader.destroy(public_id)
#             return True
#         except Exception:
#             return False

#     # products/ronaldo.jpg
#     # https://res.cloudinary.com/db16m1hsce/imag/upload/v1/products/ronaldo.jpg
#     def get_full_url(self, public_id):
#         try:
#             secure_url = cloudinary.utils.cloudinary_url(public_id, secure=True)
#             return secure_url[0]
#         except Exception:
#             return None

# Importaciones del sistema y del SDK de Cloudinary para subir, borrar y armar URLs de imágenes
import os
import cloudinary
import cloudinary.uploader
import cloudinary.utils


class CloudinaryHelper:
    """Encapsula la conexión y las operaciones básicas con Cloudinary."""

    def __init__(self):
        """Configura las credenciales de Cloudinary al instanciar la clase."""
        # Lee las credenciales desde variables de entorno; secure=True fuerza URLs HTTPS
        cloudinary.config(
            cloud_name=os.getenv("MODULO-02_CLOUD_NAME"),
            api_key=os.getenv("MODULO-02_API_KEY"),
            api_secret=os.getenv("MODULO-02_API_SECRET"),
            secure=True,
        )

    def upload_images(self, file, folder="products"):
        """Sube un archivo a Cloudinary y devuelve su URL segura y su public_id."""
        try:
            response = cloudinary.uploader.upload(file, folder=folder)
            secure_url = response.get("secure_url")
            public_id = response.get("public_id")
            # Devuelve ambos datos para poder mostrar la imagen y guardarla/borrarla por public_id
            return secure_url, public_id
        except Exception as e:
            print("ERROR DE CLOUDINARY - No se pudo subir el archivo:", repr(e))
            # Devuelve una tupla de dos None para que no falle el desempaquetado en quien llama
            return None, None

    def delete_image(self, public_id):
        """Elimina una imagen de Cloudinary usando su public_id."""
        try:
            # destroy espera el public_id (por ejemplo "products/abc123"), no la URL completa
            cloudinary.uploader.destroy(public_id)
            return True
        except Exception:
            return False

    def get_full_url(self, public_id):
        """Construye y devuelve la URL HTTPS completa a partir de un public_id."""
        try:
            secure_url = cloudinary.utils.cloudinary_url(public_id, secure=True)
            # cloudinary_url retorna una tupla (url, opciones), por eso se toma el índice [0]
            return secure_url[0]
        except Exception:
            return None