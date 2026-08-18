from modelos.producto import Producto
from modelos.usuario import Usuario

class Restaurante:
    def __init__(self) -> None:
        self._productos: list[Producto] = []
        self._usuarios: list[Usuario] = []
        self._pedidos: dict[str, str] = {}

    def agregar_producto(self, producto: Producto)-> bool:
        if self.buscar_producto(producto.nombre):
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, nombre: str) -> Producto | None:
        nombre = nombre.strip()
        for producto in self._productos:
            if producto.nombre == nombre:
                return producto
        return None

    def actualizar_producto(
            self,
            nombre: str,
            nuevo_nombre: str,
            nuevo_precio: float,
            nueva_descripcion: str,
    ) -> bool:
        producto = self.buscar_producto(nombre)
        if producto is None:
            return False


        producto.nombre = nuevo_nombre
        producto.precio = nuevo_precio
        producto.descripcion = nueva_descripcion
        return True

    def eliminar_producto(self, nombre: str) -> bool:
        producto = self.buscar_producto(nombre)
        if producto is None:
            return False
        if nombre.strip() in self._pedidos:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    def contar_productos(self) -> int:
        return len(self._productos)

    def agregar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def actualizar_usuario(self, identificacion: str, nuevo_nombre: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        if identificacion.strip() in self._pedidos.values():
            return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    def pedir_producto(self, nombre_producto: str, identificacion_usuario: str) -> bool:
        producto = self.buscar_producto(nombre_producto)
        usuario = self.buscar_usuario(identificacion_usuario)

        if producto is None or usuario is None:
            return False

        if not producto.disponible:
            return False

        producto.desactivar()
        self._pedidos[producto.nombre] = identificacion_usuario
        return True

    def obtener_identificacion_pedidos(self, nombre_producto: str) -> str | None:
        return self._pedidos.get(nombre_producto.strip())

    def obtener_nombres_unicos(self) -> set[str]:
        nombres: set[str] = set()
        for producto in self._productos:
            nombres.add(producto.nombre)
        return nombres
    

    def existe_nombre(self, nombre: str) -> bool:
        return nombre.strip() in self.obtener_nombres_unicos()
