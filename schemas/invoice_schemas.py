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
# estado	VARCHAR(20)	Certificada, anulada, etc

from pydantic import BaseModel, Field

class InvoiceSchema(BaseModel):
    id_cliente: int = Field(..., description="Identificador del cliente asociado")
    numero_interno: str = Field(..., max_length=30, description="Número interno de la factura")
    serie: str = Field(..., max_length=30, description="Serie de la factura")
    numero_dte: str = Field(..., max_length=30, description="Número del documento tributario electrónico")
    uuid: str | None = Field(None, max_length=36, description="UUID de autorización (opcional)")
    tipo_documento: str = Field(..., max_length=30, description="Tipo de documento (ej. Factura cambiaria)")
    fecha_emision: str = Field(..., description="Fecha de emisión de la factura en formato YYYY-MM-DD")
    forma_pago: str = Field(..., max_length=50, description="Forma de pago (ej. 30 días crédito)")
    plazo_dias: int | None = Field(None, description="Plazo en días para el pago (opcional)")
    subtotal: float = Field(..., description="Subtotal de la factura")
    total: float = Field(..., description="Total de la factura")
    estado: str = Field(..., max_length=20, description="Estado de la factura (ej. Certificada, anulada)")

