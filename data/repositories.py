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
    
    def actualizar(self, producto_id: int, producto_data: dict):
        # 1. Buscamos si el producto existe
        producto = self.db.query(ProductoTable).filter(ProductoTable.id == producto_id).first()
        
        if producto:
            # 2. Actualizamos dinámicamente cada campo que venga en el diccionario
            for key, value in producto_data.items():
                setattr(producto, key, value)
            
            # 3. Guardamos los cambios en la BD
            self.db.commit()
            self.db.refresh(producto)
            return producto
            
        return None # Retorna None si no encontró el ID

    def eliminar(self, producto_id: int):
        # 1. Buscamos el producto
        producto = self.db.query(ProductoTable).filter(ProductoTable.id == producto_id).first()
        
        if producto:
            # 2. Lo borramos de la BD
            self.db.delete(producto)
            self.db.commit()
            return True
            
        return False # Retorna False si no existía