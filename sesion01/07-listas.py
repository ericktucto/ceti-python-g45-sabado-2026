frutas = ["manzana", "pera", "uva", "kiwi", "mango"]

for fruta in frutas:
    print(fruta)

print(frutas)
print(frutas[0])
print(frutas[1])
print(frutas[-1])

print("-" * 15)
print(frutas[1:3])
print(frutas[:3])
print(frutas[2:])
print(frutas[:])

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(numeros)
print(numeros[::3])
print(numeros[2::3])

frutas.append("sandia")

print(frutas)

frutas.insert(0, "naranja")

print(frutas)

print("indice 5", frutas[5])
eliminado = frutas.pop(5)
print(frutas, f"Tu fruta eliminada es {eliminado}")

print("indice 3", frutas[3])

frutas[3] = "coco"

print(frutas)

lugares = ("lima", "piura", "cajamarca", "tacna", "san borja")

print(lugares)

for lugar in lugares:
    print(f"El lugar actual es {lugar}")


# lugares[0] = "chorrillos"
print(len(lugares))
print(lugares[-1])
print(lugares[1:3], type(lugares[1:3]))