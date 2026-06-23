contador = 1

while contador <=3:

    print(contador)
    contador = contador + 1

while True: # Cria Loops infinitos que são parados apenas pelo comando "break" ou crtl C no Terminal
    
    print("ISSO ESTÁ REPETINDO INFINITAMENTE!")
    
    idade = int(input("Digite sua idade: "))
    if idade <1:
        break
    else:
        print("Não tenho nada a ver com o 'break' do if")
    

