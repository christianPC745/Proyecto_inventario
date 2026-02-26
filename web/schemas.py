from pydantic import BaseModel
from typing import Optional

# Esquema para crear un producto (lo que el usuario envía)
class ProductoCreate(BaseModel):
    nombre: str
    precio: float
    stock_actual: int
    punto_reorden: int

# Esquema para mostrar un producto (lo que la API devuelve)
class ProductoResponse(ProductoCreate):
    id: int

    class Config:
        from_attributes = True