from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Importamos de nuestras capas
from data.database import get_db
from data.repositories import ProductoRepository
from web.schemas import ProductoCreate, ProductoResponse
from core.services import InventarioService

app = FastAPI(title="Sistema de Inventario - Arquitectura de Software")

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido al Sistema de Gestión de Inventario"}

# 1. Crear un producto (POST)
@app.post("/productos/", response_model=ProductoResponse)
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    return repo.guardar(producto.model_dump())

# 2. Listar todos los productos (GET)
@app.get("/productos/", response_model=List[ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    return repo.obtener_todos()

# 3. RETO ARQUITECTÓNICO: Ver productos con stock bajo (GET)
@app.get("/productos/stock-bajo/", response_model=List[ProductoResponse])
def ver_stock_bajo(db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    todos = repo.obtener_todos()
    # Usamos el servicio del CORE para filtrar (Lógica de negocio aislada)
    return InventarioService.filtrar_stock_bajo(todos)