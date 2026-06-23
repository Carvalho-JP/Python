# Nome: João Paulo Carvalho dos Santos - Exercício 08

def produto_mais_caro(nomes, preco):
    
    maior_preco = lista_precos[0]
    indice_maior = 0
    
    for i in range(1, len(lista_precos)):
        if lista_precos[i] > maior_preco:
            maior_preco = lista_precos[i]
            indice_maior = i
            
    return lista_nomes[indice_maior]


produtos = []
precos = []

while True:
    print("Registro de produtos - Digite 'sair' para sair")
    nome = input("Digite o nome do produto: ")
    if nome == "sair":
        break    
    preco = float(input(f"Digite o preço do produto: "))
    produtos.append(nome)
    precos.append(preco)

caro = produto_mais_caro(produtos, precos)

print(f"O produto mais caro é: {caro}")
    