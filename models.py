from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    telefono = Column(String(20))
    vehiculos = relationship("Vehiculo", back_populates="dueno")

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String(20), unique=True)
    modelo = Column(String(50))
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    dueno = relationship("Cliente", back_populates="vehiculos")
