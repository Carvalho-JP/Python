# Nome: João Paulo Carvalho dos Santos - Exercício 07

def calculo():
    numero = []
    num5 = 0
    onum = 0
    maior = 0
    menor = 0
    primeira_vez = 1
    for i in range(10):
        numeros = int(input("Insira um número inteiro: "))
        if numeros % 5 == 0:
            num5 += 1
        if numeros > 10 and numeros < 30:
            onum += 1
        
        if primeira_vez == 1:
            maior = numeros
            menor = numeros
            primeira_vez = 0
        else:
            if numeros > maior:
                maior = numeros
            if numeros < menor:
                menor = numeros
        numero.append(numeros)
    media = sum(numero) / len(numero)
    print(f"Média dos valores: {media}")
    print(f"Quantidade de valores multiplos de cinco: {num5}")
    print(f"Menor valor: {menor}")
    print(f"Maior valor: {maior}")

calculo() 