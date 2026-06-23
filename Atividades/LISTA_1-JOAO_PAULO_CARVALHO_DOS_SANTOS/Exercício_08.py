# Nome: João Paulo Carvalho dos Santos - Exercício 08
salario = float(input("Informe seu salário: "))
prestacao = float(input("Informe o valor da prestação: "))
maximo = salario * 0.3
if prestacao > maximo:
    print("O emprestimo não pode ser concedido")
else:
    print(f"Emprestimo de R$ {prestacao} concedido")