from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import models, schemas, database

# Crea las tablas automáticamente en Workbench
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

@app.get("/")
def read_root():
    return "Endpoint de bienvenida para verificar que la API está arriba."

@app.post("/api/v1/taller/registrar-cliente-vehiculo")
def registrar(request: schemas.RegistroRequest, db: Session = Depends(database.get_db)):
    nuevo_cliente = models.Cliente(nombre=request.cliente.nombre, telefono=request.cliente.telefono)
    db.add(nuevo_cliente)
    db.commit()
    db.refresh(nuevo_cliente)

    nuevo_vehiculo = models.Vehiculo(
        placa=request.vehiculo.placa,
        modelo=request.vehiculo.modelo,
        cliente_id=nuevo_cliente.id
    )
    db.add(nuevo_vehiculo)
    db.commit()
    return {"status": "success", "cliente_id": nuevo_cliente.id}
