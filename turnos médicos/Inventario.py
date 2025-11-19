# Inventario de tienda

inventario = {
    "Arroz oso ": 10,
    "Aceite lola": 5,
    "Leche vita ": 8
}

agotados = set()  # Guarda los productos sin stock


def vender_producto():
    print("\n--- Venta de producto ---")
    producto = input("Ingrese el nombre del producto: ")

    if producto not in inventario:
        print("El producto no existe en el inventario.\n")
        return

    cantidad = int(input("Ingrese la cantidad a vender: "))

    if inventario[producto] >= cantidad:
        inventario[producto] -= cantidad
        print(f"Venta realizada. Stock actual: {inventario[producto]}")
        
        if inventario[producto] == 0:
            agotados.add(producto)
            print(f"El producto '{producto}' está AGOTADO y fue añadido al listado.\n")
    else:
        print("No hay suficiente stock.\n")


def mostrar_inventario():
    print("\n--- Inventario actual ---")
    for producto, cantidad in inventario.items():
        print(f"{producto}: {cantidad} unidades")
    print(f"\nProductos agotados: {agotados}\n")


# Menú principal
while True:
    print("\n--- Sistema de Inventario ---")
    print("1. Vender producto")
    print("2. Mostrar inventario")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        vender_producto()
    elif opcion == "2":
        mostrar_inventario()
    elif opcion == "3":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida, intente nuevamente.\n")
