# Sistema de Restaurante

## Autor

Briggitte Dayanara Cerón Ramos

## Descripción

Este proyecto consiste en el desarrollo de un sistema básico de gestión de restaurante utilizando Python y Programación Orientada a Objetos (POO). La aplicación permite registrar productos, bebidas y clientes mediante un menú interactivo en consola, aplicando validaciones para garantizar la integridad de la información. Además, el proyecto fue organizado siguiendo una arquitectura modular e implementando algunos principios SOLID para mejorar la calidad, reutilización y mantenimiento del código.

## Objetivos

* Aplicar los conceptos de Programación Orientada a Objetos en Python.
* Implementar una estructura modular para organizar el proyecto.
* Gestionar el registro de productos, bebidas y clientes.
* Aplicar validaciones que aseguren el correcto ingreso de datos.
* Utilizar los principios SOLID para desarrollar un código más limpio, flexible y fácil de mantener.

## Estructura del Proyecto

```text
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

## Clases Implementadas

### Producto

Representa un producto disponible dentro del restaurante.

**Atributos:**

* Código
* Nombre
* Categoría
* Precio

**Método principal:**

* mostrar_informacion()

### Bebida

Hereda de la clase Producto e incorpora información adicional correspondiente al tamaño de la bebida.

**Atributo adicional:**

* Tamaño

**Método principal:**

* mostrar_informacion()

### Cliente

Representa a los clientes registrados dentro del sistema.

**Atributos:**

* Identificación
* Nombre
* Correo electrónico

**Método principal:**

* mostrar_informacion()

### Restaurante

Clase responsable de administrar las operaciones principales del sistema, como el registro y consulta de información.

**Métodos principales:**

* registrar_producto()
* registrar_cliente()
* obtener_productos()
* obtener_clientes()

## Principios de Programación Orientada a Objetos

### Encapsulamiento

Los atributos de cada clase son administrados mediante sus propios métodos, permitiendo un mejor control sobre la información.

### Herencia

La clase **Bebida** reutiliza las características de la clase **Producto**, evitando duplicar código.

### Polimorfismo

La clase **Bebida** puede utilizar y sobrescribir métodos heredados de **Producto**, adaptando su comportamiento cuando es necesario.

### Abstracción

Cada clase representa una entidad específica del restaurante, simplificando el diseño del sistema.

## Principios SOLID Aplicados

### SRP (Single Responsibility Principle)

Cada clase cumple una única responsabilidad. Por ejemplo, las clases **Producto**, **Bebida** y **Cliente** representan únicamente sus respectivas entidades, mientras que la clase **Restaurante** administra las operaciones del sistema.

### OCP (Open/Closed Principle)

El sistema puede ampliarse mediante nuevas clases o funcionalidades sin modificar el código existente. Esto facilita agregar nuevos tipos de productos o servicios manteniendo la estabilidad del proyecto.

### LSP (Liskov Substitution Principle)

La clase **Bebida** puede sustituir a **Producto** sin afectar el funcionamiento del programa, ya que conserva el comportamiento esperado de la clase base.

## Funcionalidades

* Registrar productos.
* Registrar bebidas.
* Registrar clientes.
* Consultar el listado de productos registrados.
* Consultar el listado de clientes.
* Validar la información ingresada por el usuario.
* Utilizar un menú interactivo en consola para facilitar el manejo del sistema.

## Menú Principal

```text
SISTEMA DE RESTAURANTE

1. Registrar producto
2. Registrar bebida
3. Registrar cliente
4. Listar productos
5. Listar clientes
6. Salir
```

## Conclusión

El desarrollo de este proyecto permitió fortalecer los conocimientos sobre Programación Orientada a Objetos y comprender la importancia de aplicar buenas prácticas de diseño de software. La implementación de los principios SOLID contribuyó a obtener un código más organizado, reutilizable y fácil de mantener, mientras que la estructura modular favorece futuras mejoras y ampliaciones del sistema.
