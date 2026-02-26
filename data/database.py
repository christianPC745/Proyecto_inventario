from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# El archivo de la base de datos se creará en la raíz del proyecto
SQLALCHEMY_DATABASE_URL = "sqlite:///./inventario.db"

# Engine: El motor que habla con el archivo .db
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal: La fábrica de conexiones
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base: La clase de la que heredarán nuestros modelos de tabla
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        