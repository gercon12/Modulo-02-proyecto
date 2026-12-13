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

# from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
# from sqlalchemy.orm import relationship, Mapped, mapped_column
# from db import db

# class InvoiceDetailModel(db.Model):
#     __tablename__ = 'detalle_factura'

#     id_detalle: Mapped[int] = mapped_column(Integer, primary_key=True)
#     codigo: Mapped[str] = mapped_column(String(50), nullable=False)
#     descripcion: Mapped[str] = mapped_column(String(250), nullable=False)
#     cantidad: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
#     valor_unitario: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
#     total_linea: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)

#     # Llave foránea para la relación con la tabla de facturas
#     id_factura: Mapped[int] = mapped_column(Integer, ForeignKey('facturas.id_factura'), nullable=False)

#     # Relación con la tabla de facturas
#     factura = relationship("InvoiceModel", back_populates="detalle_factura")

from decimal import Decimal
from sqlalchemy import Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from db import db


class InvoiceDetailModel(db.Model):
    __tablename__ = 'detalle_factura'

    id_detalle: Mapped[int] = mapped_column(Integer, primary_key=True)
    codigo: Mapped[str] = mapped_column(String(50), nullable=False)
    descripcion: Mapped[str] = mapped_column(String(250), nullable=False)
    cantidad: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    valor_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    total_linea: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    imagen: Mapped[str | None] = mapped_column(String(250), nullable=False)

    # Llave foránea hacia facturas
    id_factura: Mapped[int] = mapped_column(
        Integer, ForeignKey('facturas.id_factura'), nullable=False
    )

    # Relación inversa hacia facturas
    factura: Mapped["InvoiceModel"] = relationship(
        "InvoiceModel", back_populates="detalles"
    )

    def to_json(self):
        return {
            "id_detalle": self.id_detalle,
            "codigo": self.codigo,
            "descripcion": self.descripcion,
            "cantidad": float(self.cantidad),
            "valor_unitario": float(self.valor_unitario),
            "total_linea": float(self.total_linea),
            "imagen": self.imagen,
            "id_factura": self.id_factura
        }