from gestortareas.tareas import leer_archivo, agregar_tarea, guardar_tareas, listar_tareas, marcar_tarea

MENU = """== GESTOR DE TAREAS ==
1. Agregar tarea
2. Listar tareas
3. Marcar como completada
4. Salir (guardando)
"""

AGREGAR_TAREA = 1
LISTAR_TAREAS = 2
MARCAR_TAREA = 3
SALIR = 4


def mostrar_menu():
    print(MENU)


def elegir_opcion(prompt: str, mensaje_error: str = "La opción no es válida") -> int | None:
    try:
        opcion = input(prompt)
        opcion = int(opcion)
        return opcion
    except ValueError:
        print(mensaje_error)
        return None


def main() -> None:
    lista_tareas = leer_archivo()
    while True:
        mostrar_menu()

        opcion = elegir_opcion("Elige una opción: ")

        if opcion == None:
            continue

        if opcion == AGREGAR_TAREA:
            texto = input("Que deseas agregar: ").strip()
            if texto == "":
                print("No escribiste nada")
                continue

            agregar_tarea(lista_tareas, texto)
            print("Tarea agregada")

        elif opcion == LISTAR_TAREAS:
            print("-" * 15)
            listar_tareas(lista_tareas)
            print("-" * 15)
        elif opcion == MARCAR_TAREA:
            print("-" * 15)
            listar_tareas(lista_tareas)
            print("-" * 15)

            opcion_tarea = elegir_opcion("Elige una tarea para marcarla como completada: ", "No eliges una tarea")

            if opcion_tarea == None:
                continue
            
            # El uso de try/except es para cuando lanzas los errores, mirar la funcion marcar_tarea
            try:
                existoso = marcar_tarea(lista_tareas, opcion_tarea)
                if not existoso:
                    print("No eliges una tarea")
                    continue

            except ValueError:
                print("No eliges una tarea")
                continue

            print("Tarea marcada")
        elif opcion == SALIR:
            guardar_tareas(lista_tareas)
            print("Guardado existoso")
            break
        else:
            print("La opcion no es valida")
            continue

    print("Chau")