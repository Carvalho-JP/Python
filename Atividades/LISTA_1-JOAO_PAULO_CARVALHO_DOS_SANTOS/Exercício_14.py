# Nome: João Paulo Carvalho dos Santos - Exercício 14
valor_compra = float(input("Digite o valor de compra do produto: R$ "))

if valor_compra < 20.00:
    taxa_lucro = 0.45
else:
    taxa_lucro = 0.30

valor_venda = valor_compra * (1 + taxa_lucro)

print(f"O valor de venda do produto é: R$ {valor_venda:.2f}")