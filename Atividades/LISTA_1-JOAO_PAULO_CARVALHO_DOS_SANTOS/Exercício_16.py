# Nome: João Paulo Carvalho dos Santos - Exercício 16
idade = int(input("Insira sua idade: "))

if idade <= 2:
    print("Sua faixa etária é Bebê ")
elif idade > 2 and idade <= 12:
    print("Sua faixa etária é Criança")
elif idade > 12 and idade <= 23:
    print("Sua faixa etária é Adolescente")
elif idade > 23 and idade <= 70:
    print("Sua faixa etária é Adulto ")
elif idade > 70:
    print("Sua faixa etária é Idoso")