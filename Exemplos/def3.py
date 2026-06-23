def epar(x):
    return x % 2 == 0

def par_ou_impar(y):
    if epar(y):
        return "par"
    else:
        return "impar"

print(par_ou_impar(4))
print(par_ou_impar(5))