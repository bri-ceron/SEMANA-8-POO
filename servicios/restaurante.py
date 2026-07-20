from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        # Una sola lista para productos y bebidas (Liskov)
        self._productos: List[Producto] = []
        self._clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> None:
        for p in self._productos:
            if p.codigo == producto.codigo:
                raise ValueError(f"Ya existe un producto con el código '{producto.codigo}'.")
        self._productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        for c in self._clientes:
            if c.identificacion == cliente.identificacion:
                raise ValueError(f"Ya existe un cliente con la identificación '{cliente.identificacion}'.")
        self._clientes.append(cliente)

    def obtener_productos(self) -> List[Producto]:
        return self._productos

    def obtener_clientes(self) -> List[Cliente]:
        return self._clientes