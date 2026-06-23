# Nome: João Paulo Carvalho dos Santos - Exercício 10
print("Insira apenas valores reais")
numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite outro número: "))
numero3 = float(input("Digite um ultimo número: "))

if numero1 == numero2 and numero1 == numero3 and numero2 == numero3:
    print("Estes valores formam um triângulo equilatero")
elif numero1 != numero2 and numero1 != numero3 and numero2 != numero3:
    print("Esses valores formam um triângulo escaleno")
else:
    print("Esses valores formam um triângulo isóceles")
