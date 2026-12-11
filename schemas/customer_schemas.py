# Tabla 1: clientes
# Campo	Tipo PostgreSQL	Descripción
# id_cliente	SERIAL PK	Identificador
# nombre	VARCHAR(150)	Nombre o razón social
# nit	VARCHAR(20)	NIT del cliente
# direccion	VARCHAR(250)	Dirección fiscal
# correo	VARCHAR(120)	Correo electrónico
# telefono	VARCHAR(20)	Teléfono


from pydantic import BaseModel, Field, EmailStr

class CustomerSchema(BaseModel):
    nombre: str = Field(..., max_length=150)
    nit: str = Field(..., max_length=20)
    direccion: str = Field(..., max_length=250)
    correo: EmailStr = Field(...)
    telefono: str = Field(..., max_length=20)