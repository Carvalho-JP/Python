# Nome: João Paulo Carvalho dos Santos - Exercício while 02
maior = 0
menor = 0
primeira_vez = 1

while True:
    num = float(input("Digite um número: "))
    if num < 0:
        break
        
    print(f"Valor recebido: {num}")
    
    if primeira_vez == 1:
        maior = num
        menor = num
        primeira_vez = 0
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num

print(f"Maior valor: {maior}")
print(f"Menor valor: {menor}")

