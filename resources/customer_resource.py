# Importaciones de Flask, RESTful, base de datos, esquema Pydantic, modelo y validación
from flask import request
from flask_restful import Resource
from db import db
from schemas import CustomerSchema
from models import CustomerModel
from pydantic import ValidationError


class CustomerResource(Resource):

    def get(self, id_cliente=None):
        """Obtiene todos los clientes o uno en específico por su ID."""
        try:
            # Sin id_cliente se devuelve la lista completa de clientes
            if id_cliente is None:
                customers = CustomerModel.query.all()
                # Se usa list comprehension y to_json() con () para serializar cada cliente
                return [customer.to_json() for customer in customers], 200

            # Busca un cliente por clave primaria; si no existe, devuelve 404
            customer = db.session.get(CustomerModel, id_cliente)
            if not customer:
                return {"message": "Customer not found"}, 404
            return customer.to_json(), 200
        except Exception:
            return {"message": "Error retrieving customer"}, 500

    # POST /customers
    def post(self):
        """Crea un nuevo cliente a partir de un cuerpo JSON validado."""
        try:
            # Lee el JSON de la petición y lo valida con Pydantic
            data = request.get_json()
            validated_data = CustomerSchema(**data)

            # Crea la instancia del modelo con los campos ya validados
            new_customer = CustomerModel(
                nombre=validated_data.nombre,
                nit=validated_data.nit,
                direccion=validated_data.direccion,
                correo=validated_data.correo,
                telefono=validated_data.telefono,
            )

            # Guarda el nuevo registro en la base de datos y confirma la transacción
            db.session.add(new_customer)
            db.session.commit()
            return new_customer.to_json(), 201

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400
        except Exception:
            # Si falla algo tras agregar a la sesión, hacer rollback evita dejar cambios pendientes
            db.session.rollback()
            return {"message": "Hubo un error en el servidor"}, 500

    # PUT /customers/<int:id_cliente>
    def put(self, id_cliente):
        """Actualiza todos los datos de un cliente existente por su ID."""
        try:
            customer = db.session.get(CustomerModel, id_cliente)
            if not customer:
                return {"message": "Cliente no encontrado"}, 404

            # `or {}` evita un TypeError si el cuerpo JSON viene vacío o None
            data = request.get_json() or {}
            validated_data = CustomerSchema(**data)

            # Actualiza cada atributo del modelo con los valores validados
            customer.nombre = validated_data.nombre
            customer.nit = validated_data.nit
            customer.direccion = validated_data.direccion
            customer.correo = validated_data.correo
            customer.telefono = validated_data.telefono

            db.session.commit()
            return {
                "msg": "Actualización exitosa",
                "data": customer.to_json(),
            }, 200

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400

        except Exception:
            db.session.rollback()
            return {"message": "Hubo un error en el servidor"}, 500

    # DELETE /customers/<customer_id>
    def delete(self, id_cliente):
        """Elimina un cliente de la base de datos por su ID."""
        try:
            # Busca el cliente por ID (en SQLAlchemy 2.x es equivalente a db.session.get)
            customer = CustomerModel.query.get(id_cliente)
            if not customer:
                return {"message": "Customer not found"}, 404

            # Elimina el registro y confirma la transacción
            db.session.delete(customer)
            db.session.commit()
            return {"message": "Customer deleted"}, 200
        except Exception:
            db.session.rollback()
            return {"message": "Hubo un error en el servidor"}, 500


