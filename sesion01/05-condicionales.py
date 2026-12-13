nota = input("Dime cual fue tu nota: ")

nota = int(nota)

if nota <= 10:
    print("Desaprobaste")
elif 11 <= nota <= 13:
    print("Necesita subir tu nota")
    print("Debes tomar examen de recuperacion")
elif nota <= 20:
    print("Aprobastes")
else:
    print("Nota invalida")


print("Fin del script")