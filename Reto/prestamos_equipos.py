import datetime

inventario = {
    "Laptop Dell": {
        "disponible": True,
        "historial": []
    },
    "Tablet iPad": {
        "disponible": True,
        "historial": []
    },
    "Proyector Epson": {
        "disponible": False,
        "historial": [("Carlos Gómez", "2026-03-01 10:00")]
    }
}


def mostrar_equipos():
    """Muestra en pantalla todos los equipos registrados y su estado actual."""
    print("\nINVENTARIO DE EQUIPOS")
    if not inventario:
        print("No hay equipos registrados en el sistema.")
        return

    for equipo, datos in inventario.items():
        estado = "Disponible" if datos["disponible"] else "Prestado"
        print(f"- {equipo}: {estado}")


def registrar_prestamo():
    """Registra el préstamo de un equipo cambiando su estado y agregando la tupla al historial."""
    print("\nREGISTRAR PRÉSTAMO")
    mostrar_equipos()

    equipo = input("\nIngrese el nombre exacto del equipo a prestar: ").strip()

    # Validaciones
    if equipo not in inventario:
        print(f"Error: El equipo '{equipo}' no existe en el sistema.")
        return

    if not inventario[equipo]["disponible"]:
        print(f"Error: El equipo '{equipo}' ya está prestado.")
        return

    usuario = input("Ingrese el nombre del usuario que solicita el préstamo: ").strip()
    if not usuario:
        print("Error: El nombre del usuario no puede estar vacío.")
        return

    # Generar la fecha y hora actual en formato de texto
    fecha_actual = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # Guardar en una TUPLA inmutable: (usuario, fecha)
    registro_prestamo = (usuario, fecha_actual)

    # Añadir la tupla a la LISTA de historial del equipo
    inventario[equipo]["historial"].append(registro_prestamo)

    # Cambiar el estado a no disponible
    inventario[equipo]["disponible"] = False

    print(f"\n¡Éxito! El equipo '{equipo}' ha sido prestado a {usuario}.")


def devolver_equipo():
    """Marca un equipo prestado como disponible nuevamente."""
    print("\nDEVOLVER EQUIPO")
    equipo = input("Ingrese el nombre exacto del equipo a devolver: ").strip()

    # Validaciones
    if equipo not in inventario:
        print(f"Error: El equipo '{equipo}' no existe en el sistema.")
        return

    if inventario[equipo]["disponible"]:
        print(f"Error: El equipo '{equipo}' ya se encuentra disponible en la biblioteca.")
        return

    # Cambiar el estado a disponible
    inventario[equipo]["disponible"] = True
    print(f"\n¡Éxito! El equipo '{equipo}' ha sido devuelto correctamente.")


def ver_historial():
    """Muestra el historial completo de préstamos (tuplas dentro de listas)."""
    print("\nHISTORIAL COMPLETO DE PRÉSTAMOS")
    if not inventario:
        print("No hay equipos en el inventario.")
        return

    for equipo, datos in inventario.items():
        print(f"\nEquipo: {equipo}")
        historial = datos["historial"]

        if len(historial) == 0:
            print("  -> Sin préstamos registrados")
        else:
            for préstamo in historial:
                # préstamo es una tupla (usuario, fecha)
                usuario = préstamo[0]
                fecha = préstamo[1]
                print(f"  -> Usuario: {usuario} | Fecha: {fecha}")


def agregar_equipo():
    """Agrega un nuevo equipo al diccionario de inventario."""
    print("\nAGREGAR NUEVO EQUIPO")
    nuevo_equipo = input("Ingrese el nombre del nuevo equipo: ").strip()

    if not nuevo_equipo:
        print("Error: El nombre del equipo no puede estar vacío.")
        return

    if nuevo_equipo in inventario:
        print(f"Error: El equipo '{nuevo_equipo}' ya existe en el inventario.")
        return

    # Estructura del nuevo equipo
    inventario[nuevo_equipo] = {
        "disponible": True,
        "historial": []
    }

    print(f"\n¡Éxito! El equipo '{nuevo_equipo}' fue registrado en el inventario.")


def menu():
    """Despliega el menú interactivo para el usuario."""
    while True:
        print("")
        print("  SISTEMA DE PRÉSTAMOS DE EQUIPOS")
        print("")
        print("1. Ver equipos registrados")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir")
        
        opcion = input("\nSeleccione una opción (1-6): ").strip()

        if opcion == "1":
            mostrar_equipos()
        elif opcion == "2":
            registrar_prestamo()
        elif opcion == "3":
            devolver_equipo()
        elif opcion == "4":
            ver_historial()
        elif opcion == "5":
            agregar_equipo()
        elif opcion == "6":
            print("\n¡Gracias por usar el Sistema de Préstamos! Hasta luego.")
            break
        else:
            print("\nOpción no válida. Por favor, ingrese un número del 1 al 6.")


# Punto de entrada del programa
if __name__ == "__main__":
    menu()