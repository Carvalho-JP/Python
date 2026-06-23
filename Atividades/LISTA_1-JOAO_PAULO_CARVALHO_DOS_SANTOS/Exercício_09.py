# Nome: João Paulo Carvalho dos Santos - Exercício 09
peso = float(input("Informe seu peso: "))
altura = float(input("Informe sua altura: "))
imc = peso / altura**2
if imc < 20:
    print("Situação: Abaixo do peso")
elif imc >= 20 and imc < 25:
    print("Situação: Peso normal")
elif imc >= 25 and imc < 30:
    print("Situação: Sobre peso")
elif imc >= 30 and imc < 40:
    print("Situação: Obeso") 
else:
    print("Situação: Obeso Mórbido")