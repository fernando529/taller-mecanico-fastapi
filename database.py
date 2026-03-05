from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Configuración de conexión basada en tu instancia de MySQL Ubuntu
USER = "admin"
PASS = "123qwe"  # REEMPLAZA CON LA CONTRASEÑA REAL DE TU USUARIO 'admin'
HOST = "172.24.216.3"
PORT = "3306"
DB_NAME = "taller_mecanico" # Nombre del esquema que creaste en Workbench

# Construcción de la URL de conexión para MySQL usando el driver pymysql
SQLALCHEMY_DATABASE_URL = f"mysql+pymysql://{USER}:{PASS}@{HOST}:{PORT}/{DB_NAME}"

# El engine es el punto de partida para SQLAlchemy para comunicarse con MySQL
engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

# Creamos una fábrica de sesiones para interactuar con la base de datos
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para que nuestros modelos de datos (tablas) hereden de ella
Base = declarative_base()

# Función generadora para obtener la sesión de BD en cada petición de la API
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
