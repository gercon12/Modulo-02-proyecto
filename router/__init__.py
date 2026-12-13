from flask_restful import Api
from resources import CustomerResource, InvoiceDetailResource, InvoiceResource


# def register_routes(api: Api):
#     api.add_resource(CustomerResource,"/api/v1/customer")
#     api.add_resource(CustomerResource,"/api/v1/customer/<int:id_cliente>")
    
def register_routes(api: Api):
    api.add_resource(
        CustomerResource,
        "/api/v1/customer",
        "/api/v1/customer/<int:id_cliente>"
        ""
    )
    api.add_resource(
        InvoiceDetailResource,
        "/api/v1/invoice-detail",
        "/api/v1/invoice-detail/<int:id_detalle>"
    )
    api.add_resource(
        InvoiceResource,
        "/api/v1/invoice",
        "/api/invoice/<int:id_factura>"
    )