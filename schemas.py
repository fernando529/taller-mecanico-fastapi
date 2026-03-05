from pydantic import BaseModel

class ClienteSchema(BaseModel):
    nombre: str
    telefono: str

class VehiculoSchema(BaseModel):
    placa: str
    modelo: str

class RegistroRequest(BaseModel):
    cliente: ClienteSchema
    vehiculo: VehiculoSchema
