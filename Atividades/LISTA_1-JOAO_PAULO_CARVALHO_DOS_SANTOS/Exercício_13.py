# Nome: João Paulo Carvalho dos Santos - Exercício 13
nota1 = float(input("Informe sua 1ª nota: "))
nota2 = float(input("Informe sua 2ª nota: "))
nota3 = float(input("Informe sua 3ª nota: "))
falta = int(input("Informe sua quantidade de faltas: "))
media = (nota1 + nota2 + nota3) / 3
if media >= 7 and falta <= 20:
    print("Você está aprovado")
if media < 7:
    print("Você está reprovado por média")
if falta > 20:
    print("Você está reprovado por faltas")