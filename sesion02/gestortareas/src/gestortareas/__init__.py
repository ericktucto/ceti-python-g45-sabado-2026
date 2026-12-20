from gestortareas.tareas import leer_archivo

def main() -> None:
    lista_tareas = leer_archivo()
    print(lista_tareas)