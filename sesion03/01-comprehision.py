# List comprehension
# [expresion bucle condicional]
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

print("lista inicial", numeros)

print(
    "elementos doble",
    [
        numero * 2
        for numero in numeros
    ]
)

print(
    "potenciacion de elementos impares",
    [
        numero ** 2
        for numero in numeros
        if numero % 2 == 1
    ]
)

# Set comprehension
# {expresion bucle condicional}
numeros2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
cuadrados2 = {a * a for a in numeros if a % 2 == 0}

# Dict comprehension
# {clave: valor bucle condicional}

alumnos_notas = {
    "Ana": 18,
    "Mario": 11,
    "Maria": 10,
    "Carlos": 5,
    "David": 14,
    "Juan": 6
}

alumnos_aprobados = {
    nombre: nota
    for nombre, nota in alumnos_notas.items()
    if nota >= 11
}

print("Alumnos aprobados", alumnos_aprobados)
