valor1 = 10
valor2 = 20

# Função de soma!! - Primeiro modelo, resultado NA FUNÇÃO
def calcula_soma (wx, yz):
    resultado = wx + yz
    return resultado

def calcula_media (valor_somado):
    media = valor_somado / 2
    return media

# Calcula a média com return + função
print("Média é: ", calcula_soma(valor1, valor2) / 2)

#Armazenar o return em uma variavel auxiliar que já calcula
resultado = calcula_soma(valor1, valor2) / 2
print(f"O resultado é {resultado}")

# Auxiliar da função soma
soma = calcula_soma(valor1, valor2)
# Chamar a função média
calcula_media(soma)
print(f"A média é: {calcula_media(soma)}")
