# Nome: João Paulo Carvalho dos Santos - Exercício 07
horas = int(input("Informe o total de horas trabalhadas: "))
salario = horas * 19.5
if salario > 1500.0:
    print(f"Seu salário é R$ {salario - salario * 0.1}")
else:
    print(f"Seu salário é R$ {salario}")