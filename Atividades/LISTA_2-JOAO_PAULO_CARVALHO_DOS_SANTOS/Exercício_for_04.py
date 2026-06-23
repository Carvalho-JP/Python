# Nome: João Paulo Carvalho dos Santos - Exercício for 04
numero = int(input("Digite um número inteiro para encontrar seus divisores: "))

print(f"Os divisores de {numero} são: ")

for valor in range(1, numero + 1):
    if numero % valor == 0:
        print(valor)


