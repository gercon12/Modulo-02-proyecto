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
# estado	VARCHAR(20)	Certificada, anulada, etc.

# from sqlalchemy import Column, Integer, String, Date, Numeric, ForeignKey
# from sqlalchemy.orm import relationship, Mapped, mapped_column
# from db import db

# class InvoiceModel(db.Model):
#     __tablename__ = 'facturas'

#     id_factura: Mapped[int] = mapped_column(Integer, primary_key=True)   
#     numero_interno: Mapped[str] = mapped_column(String(30), nullable=False)
#     serie: Mapped[str] = mapped_column(String(30), nullable=False)
#     numero_dte: Mapped[str] = mapped_column(String(30), nullable=False)
#     uuid: Mapped[str] = mapped_column(String(36), nullable=False)
#     tipo_documento: Mapped[str] = mapped_column(String(30), nullable=False)
#     fecha_emision: Mapped[Date] = mapped_column(Date, nullable=False)
#     forma_pago: Mapped[str] = mapped_column(String(50), nullable=False)
#     plazo_dias: Mapped[int] = mapped_column(Integer, nullable=False)
#     subtotal: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
#     total: Mapped[float] = mapped_column(Numeric(12, 2), nullable=False)
#     estado: Mapped[str] = mapped_column(String(20), nullable=False)

#     #Llave foránea para la relación con la tabla de clientes
#     id_cliente: Mapped[int] = mapped_column(Integer, ForeignKey('clientes.id_cliente'), nullable=False)

#     # Relación con la tabla de clientes
#     cliente = relationship("CustomerModel", back_populates="facturas")

from datetime import date
from decimal import Decimal
from sqlalchemy import Integer, String, Date, Numeric, ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column
from db import db


class InvoiceModel(db.Model):
    __tablename__ = 'facturas'

    id_factura: Mapped[int] = mapped_column(Integer, primary_key=True)
    numero_interno: Mapped[str] = mapped_column(String(30), nullable=False)
    serie: Mapped[str] = mapped_column(String(30), nullable=False)
    numero_dte: Mapped[str] = mapped_column(String(30), nullable=False)
    uuid: Mapped[str | None] = mapped_column(String(36), nullable=True)
    tipo_documento: Mapped[str] = mapped_column(String(30), nullable=False)
    fecha_emision: Mapped[date] = mapped_column(Date, nullable=False)
    #fecha_certificacion: Mapped[date | None] = mapped_column(Date, nullable=True)
    forma_pago: Mapped[str] = mapped_column(String(50), nullable=False)
    plazo_dias: Mapped[int | None] = mapped_column(Integer, nullable=True)
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    estado: Mapped[str] = mapped_column(String(20), nullable=False)

    # Llave foránea hacia clientes
    id_cliente: Mapped[int] = mapped_column(
        Integer, ForeignKey('clientes.id_cliente'), nullable=False
    )

    # Relaciones
    cliente: Mapped["CustomerModel"] = relationship(
        "CustomerModel", back_populates="facturas"
    )
    detalles: Mapped[list["InvoiceDetailModel"]] = relationship(
        "InvoiceDetailModel", back_populates="factura"
    )