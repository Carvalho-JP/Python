lista_mercado = {"alface":6.00, "tomate":10.00, "batata":4.00, "couve": 5.00}

print(lista_mercado)

print(lista_mercado["batata"])

lista_mercado["alface"] = 7.00

lista_mercado["cebola"] = 5.00

print(lista_mercado)

#falar com Marlon -> Lista de sabado, autorização

print("batata" in lista_mercado)

if "manga" in lista_mercado:
    print(lista_mercado[manga])
else:
    print("Não tem esse item na lista do mercado!")

print(lista_mercado.keys())
print(lista_mercado.values())
