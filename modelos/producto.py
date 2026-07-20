class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo: str = self._validar_texto(codigo, "El código no debe estar vacío")
        self.nombre: str = self._validar_texto(nombre, "El nombre no debe estar vacío")
        self.categoria: str = self._validar_texto(categoria, "La categoría no debe estar vacía")
        self.precio: float = self._validar_precio(precio)

    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError(mensaje_error)
        return valor_limpio

    @staticmethod
    def _validar_precio(valor: float) -> float:
        if valor <= 0:
            raise ValueError("El precio debe ser un valor mayor a cero")
        return valor

    def mostrar_informacion(self) -> str:
        return f"Código: {self.codigo} | Nombre: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio:.2f}"