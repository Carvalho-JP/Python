nome = "Marlon"

for letra in nome:
    print(letra)
print(nome)



#Maneira tradicional de usar o for in range() - início e fim
for numero in range(1,11): # Conta de 1 até 10 (o último número do range é ignorado)
    print(f"Número {numero}")



#Usando for em range() só com o fim
for valor in range(11):
    print(f"Só com o final: {valor}")



#Usando for in range() com início, fim e passo (ou incremento)
for valor in range(0,10,2):
    print(f"Range completo {valor}")



#for in range() ao contrário
for valor in range(10,0,-1):
    print(f"Ao contrário: {valor}")



#for in range() com início, fim e passo definido pelo usuário
inicio = int(input("Digite um valor para o inicio do FOR: "))
final = int(input("Digite um valor para o fim do FOR: "))
passo = int(input("Digite um valor para o passo do FOR: "))
for valor in range(inicio,final,passo):
    print(f"Resultado: {valor}")