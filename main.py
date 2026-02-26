from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List

# Importamos de nuestras capas
from data.database import get_db
from data.repositories import ProductoRepository
from web.schemas import ProductoCreate, ProductoResponse
from core.services import InventarioService

app = FastAPI(title="Sistema de Inventario - Arquitectura de Software")
templates = Jinja2Templates(directory="web/templates")

@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    todos = repo.obtener_todos()
    alertas = InventarioService.filtrar_stock_bajo(todos)
    
    # Enviamos los datos al HTML
    return templates.TemplateResponse("index.html", {
        "request": request, 
        "productos": todos, 
        "stock_bajo": alertas
    })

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

# ==========================================
# NUEVAS RUTAS AÑADIDAS (PUT y DELETE)
# ==========================================

# 4. Actualizar un producto (PUT)
@app.put("/productos/{producto_id}", response_model=ProductoResponse)
def actualizar_producto(producto_id: int, producto: ProductoCreate, db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    producto_actualizado = repo.actualizar(producto_id, producto.model_dump())
    
    if not producto_actualizado:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
        
    return producto_actualizado

# 5. Eliminar un producto (DELETE)
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    repo = ProductoRepository(db)
    exito = repo.eliminar(producto_id)
    
    if not exito:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
        
    return {"mensaje": "Producto eliminado correctamente"}