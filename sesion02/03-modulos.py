import operaciones
from operaciones import suma, dividir as dv, PI
import operaciones as op
from calculadora.basicas import potencia
from calculadora import al_cuadrado

def main():
    print("Multipliquemos")

    numero1 = int(input("Dime un numero: "))
    numero2 = int(input("Dime un otro numero: "))

    resultado = operaciones.multiplicar(numero1, numero2)

    print(f"La multiplicacion de {numero1} y {numero2} es {resultado}")

    print("Sumemos")

    resultado = suma(numero1, numero2)

    print(f"La suma de {numero1} y {numero2} es {resultado}")

    print("Restemos")

    resultado = op.resta(numero1, numero2)

    print(f"La resta de {numero1} y {numero2} es {resultado}")

    print("Dividamos")

    resultado = dv(numero1, numero2)

    print(f"La division de {numero1} y {numero2} es {resultado}")

    print(f"El valor de PI es {PI}", op.nombre)


    print("Apliquemos la potencia")

    resultado = potencia(numero1, numero2)

    print(f"La potencia de {numero1} a la {numero2} es {resultado}")

    print(f"El cuadrado de {numero1} es {al_cuadrado(numero1)}")




main()