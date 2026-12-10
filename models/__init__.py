# Acá se importan todos los modelos para que SQLAlchemy los descubra.
# Cada vez que crees un modelo nuevo, importalo acá.
from .user import UserModel
from .customer_model import CustomerModel
from .invoice_model import InvoiceModel
from .invoice_detail_model import InvoiceDetailModel
