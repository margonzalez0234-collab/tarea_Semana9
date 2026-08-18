from modelos.producto import Producto
from modelos.usuario import Usuario 
from servicios.restaurante import Restaurante   

OPCIONES_MENU = (
    ("1", "Agregar producto"),
    ("2", "Buscar producto"),
    ("3", "Actualizar producto"),
    ("4", "Eliminar producto"),
    ("5", "Listar productos"),
    ("6", "Registrar usuario"),
    ("7", "Buscar usuario"),
    ("8", "Actualizar usuario"),
    ("9", "Eliminar usuario"),
    ("10", "Listar usuarios"),
    ("11", "Pedir producto a usuario"),
    ("12", "Listar nombres unicos"),
    ("0", "Salir")

)
def pedir_texto(mensaje: str)-> str:
    return input(mensaje).strip()


def mostrar_menu()-> None:
    print("\n--- Menú ---")
    for opcion, descripcion in OPCIONES_MENU:
        print(f"{opcion}. {descripcion}")

def agregar_producto(restaurante: Restaurante)-> None:
    print("\n--- Registrar Producto ---")
    nombre = pedir_texto("Nombre: ")
    precio = pedir_texto("Precio: ")
    descripcion = pedir_texto("Descripción: ")

    try:
        producto = Producto(nombre, precio, descripcion)
        registrado = restaurante.agregar_producto(producto)
        if registrado:
            print("Producto registrado exitosamente.")
        else:
            print("El producto ya existe. No se pudo registrar.")
    except ValueError as error:
        print(error)

def buscar_producto(restaurante: Restaurante)-> None:
    print("\n--- Buscar Producto ---")
    nombre = pedir_texto("Nombre del producto a buscar: ")
    producto = restaurante.buscar_producto(nombre)
    if producto is None:
        print("El producto no existe.")
    else:
        print(producto)

def actualizar_producto(restaurante: Restaurante)-> None:
    print("\n--- Actualizar Producto ---")
    nombre = pedir_texto("Nombre del producto a actualizar: ")

    if restaurante.buscar_producto(nombre) is None:
        print("El producto no existe. No se puede actualizar.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")
    nuevo_precio = pedir_texto("Nuevo precio: ")
    nueva_descripcion = pedir_texto("Nueva descripción: ")

    try:
        actualizado = restaurante.actualizar_producto(
            nombre, nuevo_nombre, nuevo_precio, nueva_descripcion
        )
        if actualizado:
            print("Producto actualizado exitosamente.")
        else:
            print("No se pudo actualizar el producto.")
    except ValueError as error:
        print(error)

def eliminar_producto(restaurante: Restaurante)-> None:
    print("\n--- Eliminar Producto ---")
    nombre = pedir_texto("Nombre del producto a eliminar: ")
    
    eliminado = restaurante.eliminar_producto(nombre)
    if eliminado:
        print("Producto eliminado exitosamente.")
    else:
        print("No se pudo eliminar el producto.")

def listar_productos(restaurante: Restaurante)-> None:

    print("\n--- Listar Productos ---")
    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No hay productos registrados.")
        return

    for indice, producto in enumerate(productos):
        print(f"{indice + 1}. {producto}")

    primer_producto = productos[0]
    print(f"\nPrimer producto registrado: {primer_producto.nombre}")
    print(f"Total de productos: {restaurante.contar_productos()}")

def registrar_usuario(restaurante: Restaurante)-> None:
    print("\n--- Registrar Usuario ---")
    identificacion = pedir_texto("Identificación: ")
    nombre = pedir_texto("Nombre: ")

    try:
        usuario = Usuario(identificacion, nombre)
        registrado = restaurante.agregar_usuario(usuario)
        if registrado:
            print("Usuario registrado exitosamente.")
        else:
            print("El usuario ya existe. No se pudo registrar.")
    except ValueError as error:
        print(error)

def buscar_usuario(restaurante: Restaurante)-> None:
    print("\n--- Buscar Usuario ---")
    identificacion = pedir_texto("Identificación del usuario a buscar: ")
    usuario = restaurante.buscar_usuario(identificacion)
    if usuario is None:
        print("El usuario no existe.")
    else:
        print(usuario)

def actualizar_usuario(restaurante: Restaurante)-> None:
    print("\n--- Actualizar Usuario ---")
    identificacion = pedir_texto("Identificación del usuario a actualizar: ")

    if restaurante.buscar_usuario(identificacion) is None:
        print("El usuario no existe. No se puede actualizar.")
        return

    nuevo_nombre = pedir_texto("Nuevo nombre: ")

    try:
        actualizado = restaurante.actualizar_usuario(identificacion, nuevo_nombre)
        if actualizado:
            print("Usuario actualizado exitosamente.")
        else:
            print("No se pudo actualizar el usuario.")
    except ValueError as error:
        print(error)

def eliminar_usuario(restaurante: Restaurante)-> None:
    print("\n--- Eliminar Usuario ---")
    identificacion = pedir_texto("Identificación del usuario a eliminar: ")
    eliminado = restaurante.eliminar_usuario(identificacion)
    if eliminado:
        print("Usuario eliminado exitosamente.")
    else:
        print("No se pudo eliminar el usuario.")

def listar_usuarios(restaurante: Restaurante)-> None:
    print("\n--- Listar Usuarios ---")
    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No hay usuarios registrados.")
        return

    for indice, usuario in enumerate(usuarios):
        print(f"{indice + 1}. {usuario}")

def pedir_producto_a_usuario(restaurante: Restaurante)-> None:
    print("\n--- Pedir Producto a Usuario ---")
    nombre_producto = pedir_texto("Nombre del producto: ")
    identificacion_usuario = pedir_texto("Identificación del usuario: ")

    producto = restaurante.buscar_producto(nombre_producto)
    if producto is None:
        print("El producto no existe. No se puede realizar el pedido.")
        return

    usuario = restaurante.buscar_usuario(identificacion_usuario)
    if usuario is None:
        print("El usuario no existe. No se puede realizar el pedido.")
        return

    if not producto.disponible:
        print("El producto no está disponible. No se puede realizar el pedido.")
        return  

    pedido = restaurante.pedir_producto(nombre_producto, identificacion_usuario)
    if pedido:
        print("Pedido realizado exitosamente.")
    else:
        print("No se pudo realizar el pedido.")

def listar_nombres_unicos(restaurante: Restaurante) -> None:
    print("\n--- Listar Nombres Únicos de Productos ---")
    nombres_unicos = restaurante.obtener_nombres_unicos()

    if len(nombres_unicos) == 0:
        print("No hay productos registrados.")
        return

    for nombre in sorted(nombres_unicos):
        print(f"{nombre}")

    nombre_consultado = pedir_texto("\nIngrese un nombre de producto para consultar su disponibilidad: ")
    if nombre_consultado:
        if nombre_consultado in nombres_unicos:
            producto = restaurante.buscar_producto(nombre_consultado)
            if producto.disponible:
                print(f"El producto '{nombre_consultado}' está disponible.")
        else:
           print(f"El producto '{nombre_consultado}' no esta disponible.")

def ejecutar_menu()-> None:
    restaurante = Restaurante()

    opciones = {
        "1": agregar_producto,
        "2": buscar_producto,
        "3": actualizar_producto,
        "4": eliminar_producto,
        "5": listar_productos,
        "6": registrar_usuario,
        "7": buscar_usuario,
        "8": actualizar_usuario,
        "9": eliminar_usuario,
        "10": listar_usuarios,
        "11": pedir_producto_a_usuario,
        "12": listar_nombres_unicos,

    }

    print("Opciones disponibles:", list(opciones.keys())), "y 0 para salir."

    while True:
        mostrar_menu()
        opcion = pedir_texto("Seleccione una opción: ")

        if opcion == "0":
            print("Saliendo del programa...")
            break

        accion = opciones.get(opcion)
        if accion is None:
            print("Opcion invalida.")
        else:
            accion(restaurante)

if __name__ == "__main__":
    ejecutar_menu()

            