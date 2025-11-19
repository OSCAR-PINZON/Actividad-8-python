
# Lista que almacena los pacientes (funciona como cola)
cola_pacientes = []

def agregar_paciente():
    print("\n--- Agregar paciente ---")
    nombre = input("Ingrese el nombre del paciente: ")
    edad = int(input("Ingrese la edad del paciente: "))
    especialidad = input("Ingrese la especialidad requerida: ")

    paciente = (nombre, edad, especialidad)
    cola_pacientes.append(paciente)

    print(f"Paciente {nombre} agregado correctamente.\n")


def atender_paciente():
    print("\n--- Atender paciente ---")
    if len(cola_pacientes) > 0:
        paciente_atendido = cola_pacientes.pop(0)
        print(f"Se ha atendido al paciente: {paciente_atendido[0]}\n")
    else:
        print("No hay pacientes en espera.\n")


def mostrar_pacientes():
    print("\n--- Pacientes en espera ---")
    if len(cola_pacientes) > 0:
        for i, paciente in enumerate(cola_pacientes):
            print(f"{i+1}. Nombre: {paciente[0]}, Edad: {paciente[1]}, Especialidad: {paciente[2]}")
    else:
        print("No hay pacientes en la cola.\n")


# Menú principal
while True:
    print("\n--- Sistema de Turnos Médicos ---")
    print("1. Agregar paciente")
    print("2. Atender paciente")
    print("3. Mostrar pacientes")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_paciente()
    elif opcion == "2":
        atender_paciente()
    elif opcion == "3":
        mostrar_pacientes()
    elif opcion == "4":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción no válida. Intente nuevamente.\n")
