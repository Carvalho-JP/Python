# Nome: João Paulo Carvalho dos Santos - Exercício 06

def media_situacao(n1, n2):
    media = (n1 + n2) / 2
    if media >= 6.0:
        situacao = "AP"
    else:
        situacao = "RP"
    return media, situacao


nomes = []
medias = []
situacoes = []

for i in range(15):
    print(f"Dados do {i + 1}º aluno")
    nome = input("Insira o nome: ")
    nota1 = float(input("Digite a nota 1: "))
    nota2 = float(input("Digite a nota 2: "))
    
    resultado_media, resultado_situacao = media_situacao(nota1, nota2)
    
    nomes.append(nome)
    medias.append(resultado_media)
    situacoes.append(resultado_situacao)
    print("--------------------")

print("=== LISTAGEM DOS ALUNOS ===")

for indice in range(15):
    print("Nome:", nomes[indice], "| Média:", medias[indice], "| Situação:", situacoes[indice])