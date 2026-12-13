print("--- OPERADORES ARITMETICOS ---")

# + - / * // % **

numero1 = 34
numero2 = 7

print("numero1 / numero2", numero1 / numero2)
print("numero1 // numero2", numero1 // numero2)
print("numero1 % numero2", numero1 % numero2)
print("2 ** 5", 2 ** 5)

print("--- OPERADORES COMPARACION ---")

edad = 18

print("edad >= 18", edad >= 18)

edad_texto = "18"

print("edad == 18", edad == 18)
print("edad_texto == 18", edad_texto == 18)
print("edad != 15", edad != 15)

print("--- OPERADORES LOGICOS ---")

print("True  and True  ->",   True  and True)
print("True  and False ->",  True  and False)
print("False and True  ->",   False and True)
print("False and False ->",  False and False)
print("-" * 5)
print("True  or True  ->",   True  or True)
print("True  or False ->",  True  or False)
print("False or True  ->",   False or True)
print("False or False ->",  False or False)
print("-" * 5)
print("not False ->", not False)
print("not True ->", not True)

correo_verificado = True
edad = 15
es_adulto = edad >= 18
# Pueden comprar si es adulto y tiene correo verificado
print("Pueden comprar si es adulto y tiene correo verificado", es_adulto and correo_verificado)
