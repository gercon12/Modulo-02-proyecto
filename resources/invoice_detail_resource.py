from flask import request
from flask_restful import Resource
from db import db
from schemas import InvoiceDetailSchema
from utils import CloudinaryHelper
from models import InvoiceDetailModel
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

cloudinary_helper = CloudinaryHelper()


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

    def get(self):
        try:
            invoice_details = InvoiceDetailModel.query.all()
            response = []
            for invoice_detail in invoice_details:
                response.append(invoice_detail.to_json())
            return {
                "message": "Detalle factura exitosa",
                "details": response
            }
        except Exception as e:
            print(str(e))
            return {
                "message": "Hubo un error en el servidor"
            },500

    def put(self, id_detalle):
        try:
            invoice_detail = db.session.get(InvoiceDetailModel, id_detalle)
            if not invoice_detail:
                return {"message": "Invoice detail not found"}, 404

            data = request.form
            validated_data = InvoiceDetailSchema(**data)

            old_public_id = invoice_detail.imagen
            new_public_id = old_public_id
            image = request.files.get("imagen")

            if image:
                secure_url, uploaded_public_id = cloudinary_helper.upload_images(image)
                if not secure_url:
                    return {"message": "Hubo un error al subir la imagen"}, 400
                new_public_id = uploaded_public_id

            invoice_detail.codigo = validated_data.codigo
            invoice_detail.descripcion = validated_data.descripcion
            invoice_detail.cantidad = validated_data.cantidad
            invoice_detail.valor_unitario = validated_data.valor_unitario
            invoice_detail.total_linea = validated_data.total_linea
            invoice_detail.imagen = new_public_id
            invoice_detail.id_factura = validated_data.id_factura

            db.session.commit()

            if image and old_public_id and old_public_id != new_public_id:
                cloudinary_helper.delete_image(old_public_id)

            return invoice_detail.to_json(), 200

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400
        except IntegrityError as e:
            db.session.rollback()
            return {"message": "Database integrity error", "error": str(e.orig)}, 400
        except Exception as e:
            db.session.rollback()
            return {"message": "Error updating invoice detail", "error": str(e)}, 500

    def delete(self, id_detalle):
        try:
            invoice_detail = db.session.get(InvoiceDetailModel, id_detalle)
            if not invoice_detail:
                return {"message": "Invoice detail not found"}, 404

            public_id = invoice_detail.imagen

            db.session.delete(invoice_detail)
            db.session.commit()

            if public_id:
                cloudinary_helper.delete_image(public_id)

            return {"message": "Invoice detail deleted successfully"}, 200

        except IntegrityError as e:
            db.session.rollback()
            return {"message": "Database integrity error", "error": str(e.orig)}, 400
        except Exception as e:
            db.session.rollback()
            return {"message": "Error deleting invoice detail", "error": str(e)}, 500