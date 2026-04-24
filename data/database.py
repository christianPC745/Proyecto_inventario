import os
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Capturamos la URL desde las variables de entorno que configuramos en Docker.
# Si no existe (por ejemplo, si pruebas tu código fuera de Docker), usará SQLite como respaldo.
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./inventario.db")

# Condición clave: PostgreSQL y SQLite se inician de forma ligeramente distinta
if SQLALCHEMY_DATABASE_URL.startswith("sqlite"):
    # Configuración para SQLite (local)
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
    )
else:
    # Configuración para PostgreSQL (microservicio en Docker)
    engine = create_engine(SQLALCHEMY_DATABASE_URL)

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