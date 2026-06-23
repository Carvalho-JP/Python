# Nome: João Paulo Carvalho dos Santos - Exercício 12
numero1 = float(input("Informe um valor: "))
numero2 = float(input("Informe outro valor: "))
if numero1 > numero2:
    numero1, numero2 = numero2, numero1
print(f"Ordem crescente: {numero1} - {numero2}")