
from archivos import read, write


productos_iniciales = [
    ["Hamburguesa", "Comidas", 25000],
    ["Pizza", "Comidas", 30000],
    ["Limonada", "Bebidas", 8000],
    ["Jugo natural", "Bebidas", 12000],
    ["Ensalada", "Entradas", 18000],
    ["Papas fritas", "Acompañamientos", 15000]
]

CATEGORIA_OBJETIVO = "Comidas"
UMBRAL = 20000
DESCUENTO = 0.15


def inicializar_productos():
    productos = read()

    if not productos:
        productos = productos_iniciales.copy()
        write(productos)

    return productos


def registrar_producto(productos):
    print("\n--- REGISTRAR PRODUCTO ---")

    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría: ").strip()

    if not nombre or not categoria:
        print("El nombre y la categoría son obligatorios.")
        return

    try:
        precio = float(input("Precio base: "))

        if precio <= 0:
            print("El precio debe ser mayor a cero.")
            return

    except ValueError:
        print("Debe ingresar un precio numérico.")
        return

    productos.append([nombre, categoria, precio])

    write(productos)

    print("\nProducto registrado correctamente.")


def calcular_precio_final(producto):
    nombre, categoria, precio_base = producto

    if (categoria.lower() == CATEGORIA_OBJETIVO.lower()
            and precio_base > UMBRAL):

        precio_final = precio_base * (1 - DESCUENTO)

    else:
        precio_final = precio_base

    return precio_final


def mostrar_productos(productos):
    print("\n--- MENÚ DEL RESTAURANTE ---")

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:

        nombre, categoria, precio_base = producto

        precio_final = calcular_precio_final(producto)

        print("\nProducto:", nombre)
        print("Categoría:", categoria)
        print(f"Precio base: ${precio_base:,.2f}")
        print(f"Precio final: ${precio_final:,.2f}")

        if precio_final < precio_base:
            print("Promoción aplicada: 15 % de descuento.")
        else:
            print("Sin promoción.")


def buscar_producto(productos):
    nombre = input("\nIngrese el nombre del producto: ").strip()

    encontrado = False

    for producto in productos:

        if producto[0].lower() == nombre.lower():

            precio_final = calcular_precio_final(producto)

            print("\nProducto encontrado:")
            print("Nombre:", producto[0])
            print("Categoría:", producto[1])
            print(f"Precio base: ${producto[2]:,.2f}")
            print(f"Precio final: ${precio_final:,.2f}")

            encontrado = True
            break

    if not encontrado:
        print("El producto no se encuentra registrado.")
