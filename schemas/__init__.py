# Acá se importan todos los schemas de Pydantic.
# Cada vez que crees un schema nuevo, importalo acá.
#from .user import UserCreate, UserResponse
from .customer_schemas import CustomerSchema
from .invoice_detail_schemas import InvoiceDetailSchema
from .invoice_schemas import InvoiceSchema