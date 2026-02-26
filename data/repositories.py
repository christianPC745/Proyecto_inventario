from sqlalchemy.orm import Session
from data.database import Base, engine
from sqlalchemy import Column, Integer, String, Float

# 1. Definimos la tabla física (Modelo de Datos)
class ProductoTable(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    precio = Column(Float)
    stock_actual = Column(Integer)
    punto_reorden = Column(Integer)

# Crear las tablas en el archivo .db
Base.metadata.create_all(bind=engine)

# 2. El Repositorio (Capa de Acceso)
class ProductoRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self):
        return self.db.query(ProductoTable).all()

    def guardar(self, producto_data):
        nuevo_producto = ProductoTable(**producto_data)
        self.db.add(nuevo_producto)
        self.db.commit()
        self.db.refresh(nuevo_producto)
        return nuevo_producto