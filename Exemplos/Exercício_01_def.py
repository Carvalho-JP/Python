from math import pi
def volume(r, a):
    v = (raio **2) * altura * pi
    return v

raio = int(input("Digite o raio do cilindro: "))
altura = int(input("Digite a altura do cilindro: "))
print(f"O volume do cilindro é: {volume(raio, altura):.2f}")
