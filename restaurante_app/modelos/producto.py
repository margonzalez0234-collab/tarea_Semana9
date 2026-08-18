class Producto:
    def __init__(self, nombre: str, precio: float, descripcion: str)-> None:
        self.nombre = nombre
        self.precio = precio
        self.descripcion = descripcion
        self._disponible = True

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        if not valor or not valor.strip():
            raise ValueError("El precio del producto no puede estar vacío.")
        self._precio = float(valor.strip())

    @property
    def descripcion(self) -> str:
        return self._descripcion

    @descripcion.setter
    def descripcion(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La descripción del producto no puede estar vacía.")
        self._descripcion = valor.strip()

    @property
    def disponible(self) -> bool:
        return self._disponible

    @property
    def estado(self)-> str:
        if self._disponible:
            return "Disponible"
        return "No disponible"

    def desactivar(self) -> bool:
        if not self._disponible:
            return False
        self._disponible = False
        return True

    def activar(self) -> bool:
        if self._disponible:
            return False
        self._disponible = True
        return True

    def __str__(self) -> str:
        return (
            f"Nombre: {self.nombre} | Precio: {self.precio} | "
            f"Descripción: {self.descripcion} | Estado: {self.estado}"
        )