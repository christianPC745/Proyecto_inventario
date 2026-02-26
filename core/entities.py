from dataclasses import dataclass
from typing import Optional

@dataclass
class Categoria:
    id: Optional[int] = None
    nombre: str = ""
    descripcion: str = ""

@dataclass
class Producto:
    id: Optional[int] = None
    nombre: str = ""
    precio: float = 0.0
    stock_actual: int = 0
    punto_reorden: int = 0
    categoria_id: Optional[int] = None

    def necesita_reabastecimiento(self) -> bool:
        """
        RETO ARQUITECTÓNICO: Esta es la regla de negocio pura.
        Determina si el stock actual es menor o igual al punto mínimo.
        """
        return self.stock_actual <= self.punto_reorden
    