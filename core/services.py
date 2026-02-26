
from typing import List
from core.entities import Producto

class InventarioService:
    @staticmethod
    def filtrar_stock_bajo(productos):
        # En lugar de usar p.necesita_reabastecimiento(),
        # comparamos directamente las propiedades del modelo ProductoTable
        return [p for p in productos if p.stock_actual <= p.punto_reorden]