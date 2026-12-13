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

from flask import request
from flask_restful import Resource
from db import db
from schemas import InvoiceSchema
from models import InvoiceModel
from pydantic import ValidationError

class InvoiceResource(Resource):
    
    def get(self, id_factura=None):
        try:
            if id_factura is None:
                # Obtener todas las facturas
                invoices = InvoiceModel.query.all()
                return [invoice.to_json() for invoice in invoices], 200
            
            invoice = db.session.get(InvoiceModel, id_factura)
            if not invoice:
                return {"message": "invoice not found"}, 404
            return invoice.to_json(), 200
        except Exception as e:
            return {"message": "Error retrieving invoice", "error": str(e)}, 500

    #Post / invoce:
    def post(self):
        try:
            data = request.get_json()
            validated_data = InvoiceSchema(**data)

            new_invoice = InvoiceModel(id_cliente=validated_data.id_cliente,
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
                                    estado=validated_data.estado)
            db.session.add(new_invoice)
            db.session.commit()
            return new_invoice.to_json(), 201
        
        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()},400

        except Exception:
            return { "message": "Hubo un error en el servidor"},  500







