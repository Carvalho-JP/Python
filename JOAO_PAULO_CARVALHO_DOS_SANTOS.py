# João Paulo Carvalho dos Santos - Turma A

# Exercício 1 - print e input
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

print(f"Olá {nome}! Você tem {idade} anos.")

# Exercício 2 - Operadores e if/elif/else -> :.2f
num1 = int(input("Insira um numero inteiro: "))
num2 = int(input("Insira outro número inteiro: "))

print(f"Soma dos valores: {num1 + num2}")
if num1 + num2 > 20:
    print("-> Soma alta")
elif num1 + num2 == 20:
    print("-> Soma exata")
else:
    print("-> Soma baixa")
print(f"Subtração dos valores: {num1 - num2}")
print(f"Multiplicação dos valores: {num1 * num2}")
print(f"Divisão dos valores: {num1 / num2}")

# Exercício 3 - Estrutura de repetição - for
N = int(input("Digite o número inteiro desejado: "))

for i in range(1, 11):
    print(f"{N} x {i} = {N * i}")

# Exercício 4 - Funções - def
def calcula_media(vetor):
    media = sum(vetor) / len(vetor)
    print(f"Média: {media:.2f}")
    if media >= 6.0:
        print("Aprovado")
    else:
        print("Recuperação")

lista = [7.5, 8.0, 6.5, 9.0]
calcula_media(lista)

# Exercício 5 - Listas
frutas = []

for i in range(4):
    frutas.append(input("Fruta para adicionar à lista: "))
print(f"Lista de frutas: {frutas}")
print(f"Primeira fruta: {frutas[0]}")
print(f"Ultima fruta: {frutas[-1]}")
frutas.pop(1)
print(f"Lista sem a segunda fruta: {frutas}")
frutas.sort()
print(f"Lista de frutas organizada: {frutas}")

