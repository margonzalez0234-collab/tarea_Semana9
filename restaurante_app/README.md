# Sistema de Restaurante

## Descripción

Este proyecto consiste en un sistema de consola desarrollado en Python para administrar un restaurante. Permite registrar bebidas y clientes, así como listar la información almacenada.

El proyecto fue desarrollado aplicando programación orientada a objetos, herencia y organización del código en módulos.

---

## Estructura del proyecto

```
restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── bebida.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
├── main.py
└── README.md
```

---

## Funcionalidades

El sistema permite:

- Registrar bebidas.
- Registrar clientes.
- Listar los productos registrados.
- Listar los clientes registrados.
- Salir del programa mediante un menú interactivo.

---

## Clases del proyecto

### Producto

Representa la información común de los productos.

Atributos:

- nombre
- precio

Método:

- mostrar_informacion()

---

### Bebida

Hereda de la clase Producto.

Atributos adicionales:

- tipo

Método:

- mostrar_informacion()

---

### Cliente

Representa la información de un cliente.

Atributos:

- id
- nombre
- apellido
- correo

Método:

- mostrar_informacion()

---

### Restaurante

Administra las colecciones del sistema.

Métodos principales:

- agregar_producto()
- agregar_cliente()
- listar_productos()
- listar_clientes()

---

## Ejecución

Ubicarse en la carpeta del proyecto y ejecutar:

```bash
py main.py
```

o

```bash
python main.py
```

---

## Menú del sistema

```
=== Bienvenido al Restaurante ===

1. Agregar producto
2. Agregar bebida
3. Agregar cliente

------------------------------

4. Listar productos
5. Listar clientes

------------------------------

6. Salir
```

---



---

## Autor

Danny González

Universidad Estatal Amazónica

Tecnologías de la Información

