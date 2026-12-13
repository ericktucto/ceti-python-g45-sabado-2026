edad = input("Dime cual es tu edad: ")

print(type(edad))
edad = int(edad) # casting
print(type(edad))

# print("Hola " + "Mundo")
# print(20 + "Mundo")
# print("Hola " + 20)

# Interpolacion
print(f"Tengo {edad} años, en 10 años tendre {edad + 10}")
