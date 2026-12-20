ARCHIVO = 'tareas.txt'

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
                print(linea)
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