estoque = ["Notebook", "Mouse", "Teclado"]

print(estoque)
print(estoque[-1])
estoque.append("Monitor") # Adiciona valores na lista
print(estoque)
print(estoque[-1])
novo = "Webcam"
estoque.append(novo)
print(estoque)
estoque.remove("Mouse") # Remove valores na lista
print(estoque)
print(estoque[2])


removido = estoque.pop(2)
print(removido) 
print(estoque) 


# Verificação de existencia 
print("Teclado" in estoque) # True
print("Mouse" in estoque) # False
# Boa prática: verificar antes de remover
if "Teclado" in estoque:
    estoque.remove("Teclado")

    