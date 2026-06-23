tabela = {"Alface": 0.45, "Tomate": 2.30, "Batata": 1.20}
print("Antiga Lista:")
for chave, valor in tabela.items():
    print(f"Produto: {chave} - R$ {valor} ")

tabela["cebola"] = 1.50

print("")
print("Lista após alteração:")

for chave, valor in tabela.items():
    print(f"Produto: {chave} - R$ {valor} ")