def tabuada(n):
    for num in range(1, 11):
        print(f"{n} x {num} = {n * num}")
    return n

numero = int(input("Insira o número: "))
tabuada(numero)
