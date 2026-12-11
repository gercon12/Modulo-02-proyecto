# Tabla 1: clientes
# Campo	Tipo PostgreSQL	Descripción
# id_cliente	SERIAL PK	Identificador
# nombre	VARCHAR(150)	Nombre o razón social
# nit	VARCHAR(20)	NIT del cliente
# direccion	VARCHAR(250)	Dirección fiscal
# correo	VARCHAR(120)	Correo electrónico
# telefono	VARCHAR(20)	Teléfono

# from sqlalchemy import Column, Integer, String
# from sqlalchemy.orm import relationship, Mapped, mapped_column
# from db import db

# class CustomerModel(db.Model):
#     __tablename__ = 'clientes'

#     id_cliente: Mapped[int] = mapped_column(Integer, primary_key=True)
#     nombre: Mapped[str] = mapped_column(String(150), nullable=False)
#     nit: Mapped[str] = mapped_column(String(20), nullable=False)
#     direccion: Mapped[str] = mapped_column(String(250), nullable=False)
#     correo: Mapped[str] = mapped_column(String(120), nullable=False)
#     telefono: Mapped[str] = mapped_column(String(20), nullable=False)

#     # Relación con la tabla de facturas (invoice)
#     facturas = relationship("InvoiceModel", back_populates="clientes")

from sqlalchemy import Integer, String
from sqlalchemy.orm import relationship, Mapped, mapped_column
from db import db


class CustomerModel(db.Model):
    __tablename__ = 'clientes'

    id_cliente: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    nit: Mapped[str] = mapped_column(String(20), nullable=False)
    direccion: Mapped[str] = mapped_column(String(250), nullable=False)
    correo: Mapped[str] = mapped_column(String(120), nullable=False)
    telefono: Mapped[str] = mapped_column(String(20), nullable=False)

    # Relación uno-a-muchos con facturas
    facturas: Mapped[list["InvoiceModel"]] = relationship(
        "InvoiceModel", back_populates="cliente"
    )

    def to_json(self):
        return {
            "id_cliente": self.id_cliente,
            "nombre": self.nombre,
            "nit": self.nit,
            "direccion": self.direccion,
            "correo": self.correo,
            "telefono": self.telefono
        }