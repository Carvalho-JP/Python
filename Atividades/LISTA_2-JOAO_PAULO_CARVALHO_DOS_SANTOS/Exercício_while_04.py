# Nome: João Paulo Carvalho dos Santos - Exercício while 04
numi = 0
nump = 0

while True:
    num = int(input("Digite um número inteiro: "))
    if num > 1000:
        break
    if num % 2 == 0:
        nump = nump + num
    else:
        numi = numi + num

print(f"Soma dos números pares: {nump}")
print(f"Soma dos números impares: {numi}") 