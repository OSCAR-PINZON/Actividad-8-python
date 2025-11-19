# Control de pedidos de restaurante


pedidos = []  # Lista de pedidos activos


def agregar_pedido():
    print("\n--- Agregar nuevo pedido ---")
    mesa = input("Número de mesa: ")
    platos = input("Platos pedidos (separados por coma): ")
    total = float(input("Total a pagar: "))

    pedido = {
        "mesa": mesa,
        "platos": platos.split(","),
        "total": total
    }

    pedidos.append(pedido)
    print("Pedido agregado correctamente.\n")


def entregar_pedido():
    print("\n--- Entregar pedido ---")
    mesa = input("Ingrese el número de mesa a entregar: ")

    for pedido in pedidos:
        if pedido["mesa"] == mesa:
            pedidos.remove(pedido)
            print(f"Pedido de la mesa {mesa} entregado y eliminado.\n")
            return

    print("No existe un pedido activo para esa mesa.\n")


def mostrar_pedidos():
    print("\n--- Pedidos pendientes ---")

    if len(pedidos) == 0:
        print("No hay pedidos activos.\n")
    else:
        for pedido in pedidos:
            print(f"Mesa {pedido['mesa']} - Platos: {pedido['platos']} - Total: ${pedido['total']}")
        print()


# Menú principal
while True:
    print("\n--- Sistema de Pedidos del Restaurante ---")
    print("1. Agregar pedido")
    print("2. Entregar pedido")
    print("3. Mostrar pedidos pendientes")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_pedido()
    elif opcion == "2":
        entregar_pedido()
    elif opcion == "3":
        mostrar_pedidos()
    elif opcion == "4":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida, intente nuevamente.\n")
