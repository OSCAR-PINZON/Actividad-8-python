# Control de asistencia a un seminario


import datetime

asistentes = set()  # Guarda nombres sin duplicados
registro_horas = {}  # Guarda hora de llegada por nombre


def registrar_asistencia():
    print("\n--- Registrar asistencia ---")
    nombre = input("Ingrese el nombre de la persona: ")

    if nombre in asistentes:
        print(f"{nombre} ya está registrado en la asistencia.\n")
    else:
        hora = datetime.datetime.now().strftime("%H:%M:%S")
        asistentes.add(nombre)
        registro_horas[nombre] = hora
        print(f"Asistencia registrada correctamente a las {hora}.\n")


def verificar_asistente():
    print("\n--- Verificar asistencia ---")
    nombre = input("Ingrese el nombre a verificar: ")

    if nombre in asistentes:
        print(f"{nombre} sí asistió. Hora de llegada: {registro_horas[nombre]}\n")
    else:
        print(f"{nombre} no ha sido registrado.\n")


def mostrar_total():
    print("\n--- Total de asistentes ---")
    print(f"Asistentes únicos: {len(asistentes)}\n")


# Menú principal
while True:
    print("\n--- Sistema de Asistencia al Seminario ---")
    print("1. Registrar asistencia")
    print("2. Verificar si alguien asistió")
    print("3. Mostrar número total de asistentes")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_asistencia()
    elif opcion == "2":
        verificar_asistente()
    elif opcion == "3":
        mostrar_total()
    elif opcion == "4":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida, intente nuevamente.\n")
