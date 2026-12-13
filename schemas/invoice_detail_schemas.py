# Tabla 3: detalle_factura
# Aquí almacenaremos cada producto o servicio que se factura.
# Campo	Tipo PostgreSQL	Descripción
# id_detalle	SERIAL PK	Identificador
# id_factura	INTEGER FK	Relación con facturas
# codigo	VARCHAR(50)	Código del producto
# descripcion	VARCHAR(250)	Descripción del servicio
# cantidad	NUMERIC(12,2)	Cantidad facturada
# valor_unitario	NUMERIC(12,2)	Precio unitario
# total_linea	NUMERIC(12,2)	Total del renglón

from pydantic import BaseModel, Field

class InvoiceDetailSchema(BaseModel):
    #id_detalle: int = Field(..., description="Identificador del detalle de la factura")
    id_factura: int = Field(..., description="Identificador de la factura asociada")
    codigo: str = Field(..., max_length=50, description="Código del producto")
    descripcion: str = Field(..., max_length=250, description="Descripción del servicio")
    cantidad: float = Field(..., description="Cantidad facturada")
    valor_unitario: float = Field(..., description="Precio unitario")
    total_linea: float = Field(..., description="Total del renglón")
    #imagen: str | None = Field(None, max_length=250, description="URL de la imagen del producto o servicio (opcional)")

    
    