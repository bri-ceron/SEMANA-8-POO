class Cliente:
    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion: str = self._validar_texto(identificacion, "La identificación no debe estar vacía")
        self.nombre: str = self._validar_texto(nombre, "El nombre no debe estar vacío")
        self.correo: str = self._validar_correo(correo)

    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError(mensaje_error)
        return valor_limpio

    @staticmethod
    def _validar_correo(correo: str) -> str:
        correo_limpio = correo.strip()
        if not correo_limpio:
            raise ValueError("El correo no puede estar vacío.")
        
        posicion_arroba = correo_limpio.find("@")
        if posicion_arroba == -1 or "." not in correo_limpio[posicion_arroba + 1:]:
            raise ValueError("El correo debe contener @ y un punto después del @.")
        
        return correo_limpio

    def mostrar_informacion(self) -> str:
        return f"Identificación: {self.identificacion} | Nombre: {self.nombre} | Correo: {self.correo}"
    