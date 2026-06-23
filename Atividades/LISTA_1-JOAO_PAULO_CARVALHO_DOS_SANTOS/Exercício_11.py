# Nome: João Paulo Carvalho dos Santos - Exercício 11
media = float(input("Informe sua média: "))
if media >= 7:
    print("Você está aprovado")
elif media < 7 and media > 3:
    print("Você está de recuperação")
else:
    print("Você está reprovado")