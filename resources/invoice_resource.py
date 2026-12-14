# Tabla 2: facturas
# Esta es la tabla principal del sistema. Aquí almacenaremos los datos que aparecen en la parte superior y en la sección inferior de la factura.
# Campo	Tipo PostgreSQL	Descripción
# id_factura	SERIAL PK	Identificador interno
# id_cliente	INTEGER FK	Relación con clientes
# numero_interno	VARCHAR(30)	FEL1002389
# serie	VARCHAR(30)	Serie FEL
# numero_dte	VARCHAR(30)	Número del documento
# uuid	UUID	Número de autorización
# tipo_documento	VARCHAR(30)	Factura cambiaria
# fecha_emision	DATE	Fecha de emisión
# forma_pago	VARCHAR(50)	30 días crédito
# plazo_dias	INTEGER	Días de crédito
# subtotal	NUMERIC(12,2)	Subtotal
# total	NUMERIC(12,2)	Total de factura
# estado	VARCHAR(20)	Certificada, anulada, etc.

# Importaciones de Flask, RESTful, base de datos, esquema Pydantic, modelo y validación
from flask import request
from flask_restful import Resource
from db import db
from schemas import InvoiceSchema
from models import InvoiceModel
from pydantic import ValidationError


class InvoiceResource(Resource):

    def get(self, id_factura=None):
        """Obtiene todas las facturas o una factura específica por su ID."""
        try:
            # Si no se envía id_factura, devuelve todas las facturas registradas
            if id_factura is None:
                invoices = InvoiceModel.query.all()
                # Se usa list comprehension y to_json() con () para devolver diccionarios serializables
                return [invoice.to_json() for invoice in invoices], 200

            # Busca una factura por clave primaria; si no existe, devuelve 404
            invoice = db.session.get(InvoiceModel, id_factura)
            if not invoice:
                return {"message": "invoice not found"}, 404
            return invoice.to_json(), 200
        except Exception as e:
            # Expone str(e) para facilitar depurar errores al consultar facturas
            return {"message": "Error retrieving invoice", "error": str(e)}, 500

    # POST /invoice
    def post(self):
        """Crea una nueva factura a partir de un cuerpo JSON validado."""
        try:
            # Lee el JSON de la petición y valida los campos con InvoiceSchema
            data = request.get_json()
            validated_data = InvoiceSchema(**data)

            # Construye la instancia de InvoiceModel con los datos ya validados
            new_invoice = InvoiceModel(
                id_cliente=validated_data.id_cliente,
                numero_interno=validated_data.numero_interno,
                serie=validated_data.serie,
                numero_dte=validated_data.numero_dte,
                uuid=validated_data.uuid,
                tipo_documento=validated_data.tipo_documento,
                fecha_emision=validated_data.fecha_emision,
                forma_pago=validated_data.forma_pago,
                plazo_dias=validated_data.plazo_dias,
                subtotal=validated_data.subtotal,
                total=validated_data.total,
                estado=validated_data.estado,
            )

            # Guarda la factura en la base de datos y confirma la transacción
            db.session.add(new_invoice)
            db.session.commit()
            return new_invoice.to_json(), 201

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400

        except Exception:
            # Revertir la sesión evita dejar transacciones abiertas si falla el commit
            db.session.rollback()
            return {"message": "Hubo un error en el servidor"}, 500







