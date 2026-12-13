from flask import request
from flask_restful import Resource
from db import db
from schemas import CustomerSchema
from models import CustomerModel
from pydantic import ValidationError

class CustomerResource(Resource):
    # # GET /customers
    # def get(self):
    #     try:
    #         customers = CustomerModel.query.all()
    #         result = []
    #         for customer in customers:
    #             result.append(customer.to_json())
    #         return result, 200
    #     except Exception:
    #         return {"message": "Error retrieving customers"}, 500
        
    # # GET /customers/<customer_id>
    # def get(self, id_cliente):
    #     try:
    #         customer = CustomerModel.query.get(id_cliente)
    #         if not customer:
    #             return {"message": "Customer not found"}, 404
    #         return customer.to_json(), 200
    #     except Exception:
    #         return {"message": "Error retrieving customer"}, 500

    def get(self, id_cliente=None):
        try:
            if id_cliente is None:
                customers = CustomerModel.query.all()
                return [customer.to_json() for customer in customers], 200

            customer = db.session.get(CustomerModel, id_cliente)
            if not customer:
                return {"message": "Customer not found"}, 404
            return customer.to_json(), 200
        except Exception:
            return {"message": "Error retrieving customer"}, 500
    
    # POST /customers
    def post(self):
        try:
            data = request.get_json()
            validated_data = CustomerSchema(**data)

            new_customer = CustomerModel(nombre=validated_data.nombre,
                                         nit=validated_data.nit,
                                         direccion=validated_data.direccion,
                                         correo=validated_data.correo,
                                         telefono=validated_data.telefono)

            db.session.add(new_customer)
            db.session.commit()
            return new_customer.to_json(), 201
        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400
        
    # # PUT /customers/<customer_id>
    # def put(self, id_cliente):
    #     try:
    #         customer = CustomerModel.query.get(id_cliente)
    #         if not customer:
    #             return {"message": "Cliente no encontrado"}, 404
            
    #         data = request.get_json()
    #         validated_data = CustomerSchema(nombre=data["nombre"])
    #         customer.nombre = validated_data.nombre
    #         db.session.commit()
    #         return {"msg": "Actualización exitosa",
    #                 "data": customer.to_json()}, 200
        
    #     except ValidationError as e:
    #         return {"message": "Validation error", "errors": e.errors()}, 400

    #     except Exception:
    #         return {"message": "Hubo un error en el servidor"}, 500

    # PUT /customers/<int:id_cliente>
    def put(self, id_cliente):
        try:
            customer = db.session.get(CustomerModel, id_cliente)
            if not customer:
                return {"message": "Cliente no encontrado"}, 404

            data = request.get_json() or {}
            validated_data = CustomerSchema(**data)

            customer.nombre = validated_data.nombre
            customer.nit = validated_data.nit
            customer.direccion = validated_data.direccion
            customer.correo = validated_data.correo
            customer.telefono = validated_data.telefono

            db.session.commit()
            return {
                "msg": "Actualización exitosa",
                "data": customer.to_json()
            }, 200

        except ValidationError as e:
            return {"message": "Validation error", "errors": e.errors()}, 400

        except Exception:
            db.session.rollback()
            return {"message": "Hubo un error en el servidor"}, 500

    # DELETE /customers/<customer_id>
    def delete(self, id_cliente):
        try:
            customer = CustomerModel.query.get(id_cliente)
            if not customer:
                return {"message": "Customer not found"}, 404
            db.session.delete(customer)
            db.session.commit()
            return {"message": "Customer deleted"}, 200
        except Exception:
            return {"message": "Hubo un error en el servidor"}, 500     
        


