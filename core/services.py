
from typing import List
from core.entities import Producto

class InventarioService:
    @staticmethod
    def filtrar_stock_bajo(productos: List[Producto]) -> List[Producto]:
        """
        Recibe una lista de productos y devuelve solo los que 
        cumplen la condición de 'necesita_reabastecimiento'.
        """
        return [p for p in productos if p.necesita_reabastecimiento()]
    