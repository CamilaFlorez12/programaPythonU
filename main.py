from funciones import (
    inicializar_productos,
    registrar_producto,
    mostrar_productos,
    buscar_producto
)


def menu():
    productos = inicializar_productos()

    while True:

        print("\n================================")
        print("     SISTEMA DE RESTAURANTE")
        print("================================")
        print("1. Mostrar menú de productos")
        print("2. Registrar nuevo producto")
        print("3. Buscar producto")
        print("4. Salir")
        print("================================")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":

            mostrar_productos(productos)

        elif opcion == "2":

            registrar_producto(productos)

        elif opcion == "3":

            buscar_producto(productos)

        elif opcion == "4":

            print("\nGracias por utilizar el sistema.")
            break

        else:

            print("\nOpción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
