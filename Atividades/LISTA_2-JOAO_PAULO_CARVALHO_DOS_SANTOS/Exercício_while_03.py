# Nome: João Paulo Carvalho dos Santos - Exercício while 03
acumulador21 = 0
acumulador50 = 0

while True:
    print("Informe -99 para sair")
    
    idade = int(input("Informe sua idade: "))
    if idade == -99:
        break
    if idade < 21:
        acumulador21 = acumulador21 + 1
    if idade > 50:
        acumulador50 = acumulador50 + 1

print(f"Total de pessoas com menos de 21 anos: {acumulador21}")
print(f"Total de pessoas com mais de 50 anos: {acumulador50} ")
