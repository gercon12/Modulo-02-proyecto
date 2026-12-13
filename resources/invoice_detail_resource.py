from flask import request
from flask_restful import Resource
from db import db
from schemas import InvoiceDetailSchema
from utils import CloudinaryHelper
from models import InvoiceDetailModel
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

cloudinary_helper = CloudinaryHelper


# class InvoiceDetailResource(Resource):
#     def post(self):
#         try:
#             # Validar los datos de la solicitud
#             data = request.get_json()
#             validated_data = InvoiceDetailSchema(**data)

#             # Crear un nuevo detalle de factura
#             new_invoice_detail = InvoiceDetailModel(
#                 codigo=validated_data.codigo,
#                 descripcion=validated_data.descripcion,
#                 cantidad=validated_data.cantidad,
#                 valor_unitario=validated_data.valor_unitario,
#                 total_linea=validated_data.total_linea,
#                 imagen=validated_data.imagen,
#                 id_factura=validated_data.id_factura
#             )

#             # Agregar el nuevo detalle de factura a la sesión y guardar en la base de datos
#             db.session.add(new_invoice_detail)
#             db.session.commit()
#             return new_invoice_detail.to_json(), 201

#         # Manejar errores de validación de Pydantic
#         except ValidationError as e:
#             return {"message": "Validation error", "errors": e.errors()}, 400
#         except Exception as e:
#             return {"message": "Error creating invoice detail", "error": str(e)}, 500


# class InvoiceDetailResource(Resource):
#     def post(self):
#         try:
#             # Validar los datos de la solicitud
#             data = request.form
#             validated_data = InvoiceDetailSchema(**data)
#             image = request.files.get("imagen")

#             if not image:
#                 return {
#                     "message": "La imagen es obligatoria"
#                 },400

#             secure_url, public_id = cloudinary_helper.upload_images(image)
#             if not secure_url:
#                 return {
#                     "message": "Hubo un error al subir la imagen"
#                 },400

#             # Crear un nuevo detalle de factura
#             new_invoice_detail = InvoiceDetailModel(
#                 codigo=validated_data.codigo,
#                 descripcion=validated_data.descripcion,
#                 cantidad=validated_data.cantidad,
#                 valor_unitario=validated_data.valor_unitario,
#                 total_linea=validated_data.total_linea,
#                 imagen=public_id,
#                 id_factura=validated_data.id_factura
#             )

#             # Agregar el nuevo detalle de factura a la sesión y guardar en la base de datos
#             db.session.add(new_invoice_detail)
#             db.session.commit()
#             return new_invoice_detail.to_json(), 201

#         # Manejar errores de validación de Pydantic
#         except ValidationError as e:
#             return {"message": "Validation error", "errors": e.errors()}, 400
#         except Exception as e:
#             return {"message": "Error creating invoice detail", "error": str(e)}, 500

#     def get(self):
#         try:
#             invoice_details = InvoiceDetailModel.query.all()
#             response = []
#             for invoice_detail in invoice_details:
#                 response.append(invoice_detail.to_json())
#             return {
#                 "message": "Detalle factura exitosa",
#                 "details": response
#             }
#         except Exception as e:
#             print(str(e))
#             return {
#                 "message": "Hubo un error en el servidor"
#             },500

class InvoiceDetailResource(Resource):
    def post(self):
        try:
            data = request.form
            validated_data = InvoiceDetailSchema(**data)
            image = request.files.get("imagen")

            if not image:
                return {"message": "La imagen es obligatoria"}, 400

            secure_url, public_id = cloudinary_helper.upload_images(image)
            if not secure_url:
                return {"message": "Hubo un error al subir la imagen"}, 400

            new_invoice_detail = InvoiceDetailModel(
                codigo=validated_data.codigo,
                descripcion=validated_data.descripcion,
                cantidad=validated_data.cantidad,
                valor_unitario=validated_data.valor_unitario,
                total_linea=validated_data.total_linea,
                imagen=public_id,
                id_factura=validated_data.id_factura,
            )

            db.session.add(new_invoice_detail)
            db.session.commit()
            return new_invoice_detail.to_json(), 201

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400
        except IntegrityError as e:
            db.session.rollback()
            return {"message": "Database integrity error", "error": str(e.orig)}, 400
        except Exception as e:
            db.session.rollback()
            return {"message": "Error creating invoice detail", "error": str(e)}, 500