def perfeito(n):
    if n < 1:
        return False
    
    soma = 0
    for i in range(1, n):
        if n % i == 0:
            soma += i
    
    return n

numero = int(input("Digite um número: "))

if perfeito(numero):
    print(f"O número {numero} é um número perfeito.")
else:
    print(f"O número {numero} não é um número perfeito.")

