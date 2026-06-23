# Nome: João Paulo Carvalho dos Santos - Exercício while 01
contador = 0
acumulador = 0

while True: 
    numero = int(input("Digite um número : "))
    if numero < 0:
        break
    contador = contador + numero
    acumulador = acumulador + 1
   
print(f"Soma = {contador}")
print(f"Média = {contador/acumulador}")