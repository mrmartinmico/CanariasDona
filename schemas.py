from datetime import datetime
from pydantic import BaseModel

# --- ESQUEMAS PARA ISLAS ---
class IslaBase(BaseModel):
    nombre: str

class IslaCreate(IslaBase):
    pass

class Isla(IslaBase):
    id: int

    class Config:
        from_attributes = True


# --- ESQUEMAS PARA CATEGORÍAS ---
class CategoriaBase(BaseModel):
    nombre: str
    descripcion: str | None = None

class CategoriaCreate(CategoriaBase):
    pass

class Categoria(CategoriaBase):
    id: int

    class Config:
        from_attributes = True


# --- ESQUEMAS PARA MUNICIPIOS ---
class MunicipioBase(BaseModel):
    nombre: str
    isla_id: int

class MunicipioCreate(MunicipioBase):
    pass

class Municipio(MunicipioBase):
    id: int

    class Config:
        from_attributes = True


# --- ESQUEMAS PARA ARTÍCULOS (HU-03) ---
class ArticuloBase(BaseModel):
    titulo: str
    descripcion: str
    donante_nombre: str
    categoria_id: int
    municipio_id: int

class ArticuloCreate(ArticuloBase):
    donante_contacto: str  # Se pide al crear, pero NO se devuelve en el listado público

class Articulo(ArticuloBase):
    id: int
    estado: str

    class Config:
        from_attributes = True


# --- ESQUEMAS PARA SOLICITUDES Y PRIVACIDAD (HU-04 y HU-05) ---
class SolicitudCreate(BaseModel):
    articulo_id: int
    beneficiario_nombre: str
    beneficiario_contacto: str
    mensaje: str

# Respuesta inicial (HU-04): oculta datos de contacto de ambas partes
class SolicitudPublica(BaseModel):
    id: int
    articulo_id: int
    beneficiario_nombre: str
    mensaje: str
    estado: str
    fecha_creacion: datetime

    class Config:
        from_attributes = True

# Respuesta tras aceptación (HU-05): revela mutuamente los contactos
class SolicitudConContacto(SolicitudPublica):
    beneficiario_contacto: str
    donante_nombre: str
    donante_contacto: str
    aviso_privacidad: str
    