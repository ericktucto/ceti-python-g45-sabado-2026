contador = 1
while contador <= 30:
    if contador % 2 == 0:
        print("contador es par")
        contador += 1
        continue

    if contador == 17:
        print("Interrumpiendo bucle")
        break

    print("contador es:", contador)
    # contador = contador + 1
    contador += 1

print ("Fin de bucle WHILE")


for numero in range(1, 31):
    if contador % 2 == 0:
        print("contador es par")
        continue

    if contador == 17:
        print("Interrumpiendo bucle")
        break

    print("contador es:", contador)

print ("Fin de bucle FOR")

for letra in "Hola Mundo":
    print(letra)