from flask_restful import Api
from resources import CustomerResource


# def register_routes(api: Api):
#     api.add_resource(CustomerResource,"/api/v1/customer")
#     api.add_resource(CustomerResource,"/api/v1/customer/<int:id_cliente>")
    
def register_routes(api: Api):
    api.add_resource(
        CustomerResource,
        "/api/v1/customer",
        "/api/v1/customer/<int:id_cliente>"
    )