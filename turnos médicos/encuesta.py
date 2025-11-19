# Encuesta de satisfacción de clientes

respuestas = []  # Guarda las tuplas (cliente, puntuación, comentario)


def registrar_respuesta():
    print("\n--- Registrar respuesta ---")
    cliente = input("Ingrese el nombre del cliente: ")
    puntuacion = int(input("Ingrese la puntuación (1 a 10): "))
    comentario = input("Comentario del cliente: ")

    respuestas.append((cliente, puntuacion, comentario))
    print("Respuesta registrada correctamente.\n")


def calcular_media():
    if len(respuestas) == 0:
        print("No hay respuestas registradas.\n")
        return

    total = sum(r[1] for r in respuestas)
    media = total / len(respuestas)
    print(f"La media de satisfacción es: {media:.2f}\n")


def comentarios_negativos():
    print("\n--- Comentarios negativos (puntuación < 5) ---")
    negativos = [r for r in respuestas if r[1] < 5]

    if len(negativos) == 0:
        print("No existen comentarios negativos.\n")
    else:
        for cliente, puntuacion, comentario in negativos:
            print(f"{cliente} ({puntuacion}): {comentario}")
        print()


# Menú principal
while True:
    print("\n--- Sistema de Encuestas ---")
    print("1. Registrar respuesta")
    print("2. Calcular media de satisfacción")
    print("3. Mostrar comentarios negativos")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_respuesta()
    elif opcion == "2":
        calcular_media()
    elif opcion == "3":
        comentarios_negativos()
    elif opcion == "4":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida, intente nuevamente.\n")
