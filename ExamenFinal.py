planes = {
    "F001": ["Plan básico", "mensual", 1, False, False, "Libre"],
    "F002": ["Plan full", "mensual", 1, True, True, "Libre"],
    "F003": ["Plan estudiante", "trimestral", 3, False, True, "Tarde"],
    "F004": ["Plan senior", "trimestral", 3, True, False, "Mañana"],
    "F005": ["Plan anual pro", "anual", 12, True, True, "Libre"],
    "F006": ["Plan nocturno", "mensual", 1, False, True, "Noche"]
}

inscripciones = {
    "F001": [14990, 30],
    "F002": [22990, 10],
    "F003": [39990, 0],
    "F004": [35990, 6],
    "F005": [159990, 2],
    "F006": [18990, 15]
}


def mostrar_menu():
    print("===== MENÚ =====")
    print("1. cupos por tipo de plan (codigo)")
    print("2. busqueda de planes por rango de precio")
    print("3. Actualizar precio")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")


def validar_plan(codigo):
    return codigo in planes


def cupo_plan():
    codigo = input("ingrese codigo: ")

    if validar_plan(codigo):
        print("Nombre:", planes[codigo][0])
        print("Cupos:", inscripciones[codigo][1])
    else:
        print("Plan no encontrado.")


def buscar_por_precio():
    minimo = int(input("Precio mínimo: "))
    maximo = int(input("Precio máximo: "))
    print("planes encontrado:" [planes])


def actualizar_precio():
    codigo = input("Código: ")

    if validar_plan(codigo):
        nuevo = int(input("Nuevo precio: "))
        inscripciones[codigo][0] = nuevo
        print("Precio actualizado.")
    else:
        print("Plan no encontrado.")


def agregar_plan():
    codigo = input("Código: ")

    if validar_plan(codigo):
        print("Ese código ya existe.")
        return

    nombre = input("Nombre: ")
    tipo = input("Tipo: ")
    horario = input("Ingrese duracion (mensual): ")
    input("¿incluye acceso de piscina? (s/n): ")
    input("¿inclye clases grupales? (s/n): ")

    precio = int(input("Precio: "))
    cupos = int(input("Cupos: "))

    planes[codigo] = [nombre, tipo, horario]
    inscripciones[codigo] = [precio, cupos]

    print("Plan agregado.")


def eliminar_plan():
    codigo = input("Código: ")

    if validar_plan(codigo):
        del planes[codigo]
        del inscripciones[codigo]
        print("Plan eliminado.")
    else:
        print("Plan no encontrado.")


while True:
    mostrar_menu()

    try:
        opcion = int(input("Opción: "))
    except:
        print("Ingrese un número.")

    if opcion == 1:
        cupo_plan()
    elif opcion == 2:
        buscar_por_precio()
    elif opcion == 3:
        actualizar_precio()
    elif opcion == 4:
        agregar_plan()
    elif opcion == 5:
        eliminar_plan()
    elif opcion == 6:
        print("Programa finalizado.")
        break
    else:
        print("Opción inválida.")