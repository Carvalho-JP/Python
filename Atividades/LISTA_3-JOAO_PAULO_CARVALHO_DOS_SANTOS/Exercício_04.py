# Nome: João Paulo Carvalho dos Santos - Exercício 04

def pesquisar_elemento(vetor, numero):
    for i in range(len(vetor)):
        if vetor[i] == numero:
            return i
    return -1

lista = []

for i in range(8):
    num = int(input(f"Digite o {i+1}º número para preencher o vetor: "))
    lista.append(num)

numero_pesquisa = int(input("Digite um número para pesquisar no vetor: "))

posicao = pesquisar_elemento(lista, numero_pesquisa)

if posicao != -1:
    print(f"O número existe no vetor e está na posição {posicao}.")
else:
    print("O número não existe no vetor.")

