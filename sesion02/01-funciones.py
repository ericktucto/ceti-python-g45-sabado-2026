numero = 18
numero = "diez"

def enviar_correo():
    pass

def saludar():
    print("Hola, Erick")

saludar()

def saludar2(nombre):
    print(f"Hola, {nombre}")
    


saludar2("Juan")


def saludar3(nombre, saludo_inicial = "Hola"):
    print(f"{saludo_inicial}, {nombre}")

saludar3("Pedro")
saludar3("Pedro", "Buenas noches")
saludar3(saludo_inicial="Buenas tardes", nombre="Ana")

def area_reactangulo(base: int, altura: int) -> int:
    """Esta funcion calcula el area de un rectangulo
    Ejemplo:
        - area_reactangulo(5, 20) # esto retorna 100
        - area_reactangulo(2, 20) # esto retorna 40
        - area_reactangulo(5, 10) # esto retorna 50
    """
    return base * altura


area1 = area_reactangulo(5, 20)

print(f"El area de tu terreno es {area1}")

print(
    area_reactangulo("Hola", 10)
)


x = 5
def f():
    y = 10
    return x + y

print(f())

# print(y)

