# Nome: João Paulo Carvalho dos Santos - Exercício 02
import math

numero = float(input("Digite um número: "))

if numero >= 0:
    raiz = math.sqrt(numero)
    print("A raiz quadrada do número é:", raiz)
else:
    quadrado = numero ** 2
    print("O quadrado do número é:", quadrado)
