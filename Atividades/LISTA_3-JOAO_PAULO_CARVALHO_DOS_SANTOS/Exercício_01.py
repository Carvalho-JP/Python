# Nome: João Paulo Carvalho dos Santos - Exercício 01

numeros = []

def adicionar():
    num = int(input("Insira um número par de 2 a 20: "))
    if num %2 == 0:
        numeros.append(num)
    else:
        print("Esse número não é par!")                 
    print(numeros)
    

while True:
    adicionar()
    verificar = int(input("Para sair digite 1, caso contrário digite um número aleatório: "))
    if verificar == 1:
        break 
