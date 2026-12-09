from datetime import datetime
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base

class Isla(Base):
    __tablename__ = "islas"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    
    municipios = relationship("Municipio", back_populates="isla")

class Municipio(Base):
    __tablename__ = "municipios"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    isla_id = Column(Integer, ForeignKey("islas.id"))
    
    isla = relationship("Isla", back_populates="municipios")

class Categoria(Base):
    __tablename__ = "categorias"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    descripcion = Column(String)

class Articulo(Base):
    __tablename__ = "articulos"
    
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, index=True, nullable=False)
    descripcion = Column(String, nullable=False)
    estado = Column(String, default="Disponible", nullable=False)
    donante_nombre = Column(String, nullable=False)
    donante_contacto = Column(String, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)
    municipio_id = Column(Integer, ForeignKey("municipios.id"), nullable=False)
    
    categoria = relationship("Categoria")
    municipio = relationship("Municipio")
    solicitudes = relationship("Solicitud", back_populates="articulo")

class Solicitud(Base):
    __tablename__ = "solicitudes"
    
    id = Column(Integer, primary_key=True, index=True)
    articulo_id = Column(Integer, ForeignKey("articulos.id"), nullable=False)
    beneficiario_nombre = Column(String, nullable=False)
    beneficiario_contacto = Column(String, nullable=False)
    mensaje = Column(String, nullable=False)
    estado = Column(String, default="Pendiente", nullable=False)  # Pendiente, Aceptada, Rechazada, Entregada
    fecha_creacion = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    articulo = relationship("Articulo", back_populates="solicitudes")
    