import random

secreto = random.randint(1, 100)

print("=== ADIVINA EL NUMERO ===")
print("Pienso un numero del 1 al 100")

elegido = 0
intentos = 0


while True:
    try:
        elegido = input("Dime un numero: ")
        elegido = int(elegido)
    except ValueError:
        print("Numero invalido")
        continue

    intentos += 1

    if elegido == secreto:
        break

    print("Muy bajo" if elegido < secreto else "Muy alto")

print(f"!Correcto¡ En {intentos} intentos")