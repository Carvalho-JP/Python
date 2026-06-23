# Nome: João Paulo Carvalho dos Santos - Exercício 15
temperatura = int(input("Insira a temperatura atual: "))

if temperatura <= 15:
    print("Está muito frio")
elif temperatura > 15 and temperatura < 23:
    print("Está frio")
elif temperatura >= 23 and temperatura < 26:
    print("Está agradável")
elif temperatura >= 26 and temperatura < 31:
    print("Está calor")
elif temperatura >= 31:
    print("Está muito quente")