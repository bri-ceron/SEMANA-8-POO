from modelos.producto import Producto

class Bebida(Producto):
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamano: str) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamano: str = self._validar_texto(tamano, "El tamaño no debe estar vacío")

    def mostrar_informacion(self) -> str:
        info_base = super().mostrar_informacion()
        return f"{info_base} | Tamaño: {self.tamano}"