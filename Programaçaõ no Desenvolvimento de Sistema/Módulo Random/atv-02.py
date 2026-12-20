import random 

mega_sena = []

while (len(mega_sena) < 6):
    numeros = (random.randrange(1,61))
    if (not(numeros in mega_sena)):
        print(numeros)
        mega_sena.append(numeros)

print(mega_sena)
