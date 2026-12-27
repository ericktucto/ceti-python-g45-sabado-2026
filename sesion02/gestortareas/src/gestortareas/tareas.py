ARCHIVO = 'tareas.txt'

def agregar_tarea(tareas: list[dict], texto: str) -> None:
    tareas.append({
        "texto": texto,
        "hecha": False
    })

def marcar_tarea(tareas: list[dict], opcion: int) -> bool:
    indice = opcion - 1

    if indice < 0:
        # raise ValueError()
        return False

    try:
        tareas[indice]["hecha"] = True
        return True
    except IndexError:
        # raise ValueError()
        return False
    

def listar_tareas(tareas: list[dict]) -> None:
    if len(tareas) == 0:
        print("No tienes tareas guardadas")

    for indice, tarea in enumerate(tareas):
        opcion = indice + 1
        texto = tarea["texto"]
        corchetes = "[x]" if tarea["hecha"] else "[ ]"

        print(f"{opcion}. {corchetes} {texto}")


def guardar_tareas(tareas: list[dict]) -> None:
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        for tarea in tareas:
            texto: str = tarea["texto"].strip()
            hecha = "1" if tarea["hecha"] else "0"

            archivo.write(f"{hecha}|{texto}\n")

def leer_archivo() -> list[dict]:
    """Lee el archivo tareas.txt y retorna una lista de tareas
    Ejemplo
        - [
            {"texto": "Salir a comprar pan", "hecha": True}
        ]
    """
    tareas = []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if linea == "":
                    continue

                hecha, texto = linea.split("|")
                tareas.append({
                    "texto": texto,
                    "hecha": True if hecha == "1" else False
                })
        return tareas

    except FileNotFoundError:
        print(f"No existe el archivo {ARCHIVO}")
        return []