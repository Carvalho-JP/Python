# Nome: João Paulo Carvalho dos Santos - Exercício 03

nomes = []
salarios = []
novos_salarios = []

print("Digite o nome e o salário de 20 pessoas:")
for i in range(20):
    nome = input(f"Digite o nome da {i + 1}ª pessoa: ")
    salario = float(input("Salário atual: R$ "))
    
    nomes.append(nome)
    salarios.append(salario)

def calcular_reajuste():
    for salario in salarios:
        novo_valor = salario * 1.08
        novos_salarios.append(novo_valor)

calcular_reajuste()

print("\n--- Resultado dos reajustes ---")
for i in range(20):
    print(f"{i + 1}. Nome: {nomes[i]} | Novo Salário: R$ {novos_salarios[i]:.2f}")