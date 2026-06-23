inicio = int(input("Insira o número que iniciará a contagem regressiva: "))
msg = input("Escreva uma mensagem de celebração: ")
def contagem(x):
    for i in range(x, 0, -1):
        print(i)
    print(msg)

contagem(inicio)
