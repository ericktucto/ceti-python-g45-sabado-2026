def numeros_impares():
    n = 0
    while True:
        n += 1
        if n % 2 == 0:
            continue
        yield n



for impar in numeros_impares():
    if impar == 3333:
        break

    print(impar)