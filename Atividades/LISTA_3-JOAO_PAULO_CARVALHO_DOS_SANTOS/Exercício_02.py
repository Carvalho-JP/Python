# Nome: João Paulo Carvalho dos Santos - Exercício 02

NUM = []

print("Por favor, digite 15 números inteiros:")
for i in range(15):
    numero = int(input(f"Digite o {i + 1}º número: "))
    NUM.append(numero)

def verificar():
    print("\n--- Resultado da Listagem ---")
    
    for numero in NUM:
        if numero % 2 == 0:
            print(f"Número {numero}: par")
        else:
            print(f"Número {numero}: ímpar")

verificar()