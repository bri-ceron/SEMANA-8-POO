from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente

def menu():
    restaurante = Restaurante()

    while True:
        print("\n======================================")
        print("        SISTEMA DE RESTAURANTE        ")
        print("======================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("6. Salir")
        print("======================================")
        
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                print("\n--- Registrar Producto ---")
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                nuevo_producto = Producto(codigo, nombre, categoria, precio)
                restaurante.registrar_producto(nuevo_producto)
                print("¡Producto registrado con éxito!")

            elif opcion == "2":
                print("\n--- Registrar Bebida ---")
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                categoria = input("Categoría: ")
                precio = float(input("Precio: "))
                tamano = input("Tamaño (ej. Personal, Litro): ")
                nueva_bebida = Bebida(codigo, nombre, categoria, precio, tamano)
                restaurante.registrar_producto(nueva_bebida)
                print("¡Bebida registrada con éxito!")

            elif opcion == "3":
                print("\n--- Registrar Cliente ---")
                identificacion = input("Identificación: ")
                nombre = input("Nombre: ")
                correo = input("Correo electrónico: ")
                nuevo_cliente = Cliente(identificacion, nombre, correo)
                restaurante.registrar_cliente(nuevo_cliente)
                print("¡Cliente registrado con éxito!")

            elif opcion == "4":
                print("\n--- Lista de Productos y Bebidas ---")
                productos = restaurante.obtener_productos()
                if not productos:
                    print("No hay productos registrados.")
                else:
                    for p in productos:
                        # Aquí se aplica el polimorfismo de forma limpia
                        print(p.mostrar_informacion())

            elif opcion == "5":
                print("\n--- Lista de Clientes ---")
                clientes = restaurante.obtener_clientes()
                if not clientes:
                    print("No hay clientes registrados.")
                else:
                    for c in clientes:
                        print(c.mostrar_informacion())

            elif opcion == "6":
                print("\nGracias por usar el sistema. ¡Hasta luego!")
                break
            else:
                print("Opción inválida. Por favor, intente de nuevo.")
                
        except ValueError as e:
            print(f"\n[ERROR]: {e}")

if __name__ == "__main__":
    menu()