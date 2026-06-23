# Nome: João Paulo Carvalho dos Santos - Exercício 05

def analizar_vetor(vetor):
    print(f"\nVetor Preenchido: {vetor}")

    maiores_30 = 0
    soma = 0

    for i in vetor:
        if i > 30:
            maiores_30 += 1
            soma += i

    print(f"Quantidade de números maiores que 30: {maiores_30}")
    print(f"Soma desses números: {soma}")

numeros = []
for num in range(8):
    numeros.append(int(input(f"Digite o {num + 1}º número: ")))

analizar_vetor(numeros)
