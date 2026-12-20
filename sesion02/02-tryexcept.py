cargando = True
try:
    elegido = input("Dime un numero: ")
    elegido = int(elegido)
    resultado = 10 / elegido
except ZeroDivisionError:
    print("No puedes usar 0 para un division")
except ValueError:
    print("No pasaste un numero valido")
else:
    print("El resultado es", resultado)
finally:
    cargando = False
    print("Siempre me ejecuto")