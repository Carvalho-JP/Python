produtos = ["Notebook", "Mouse", "Teclado", "Monitor"]
print(produtos[0]) # Notebook ← primeiro
print(produtos[2]) # Teclado
print(produtos[-1]) # Monitor ← último (índice negativo)
print(produtos[-2]) # Teclado
# Modificar um elemento
produtos[1] = "Webcam"
print(produtos) # ["Notebook", "Webcam", "Teclado", "Monitor"]

""" -1 é sempre o ultimo valor dentro das chaves e 0 o primeiro """

tamanho = len(produtos) # Retorna quantos  itens há na lista, neste caso 4

# Uso prático: pegar o último índice
ultimo_indice = len(produtos) - 1
print(produtos[ultimo_indice]) # Monitor

# Mostrando a 3ª posição
ultimo_valor = tamanho - 1
print(f"Valor da terceira posição: {produtos[ultimo_valor]}")


# Com for - Sem range 
for produto in produtos:
    print(produto)

# Com for in range
for i in range(len(produtos)):
    print(f"Valor índice: {i}")
    print(f"Valor produto: {produtos[i]}")

    