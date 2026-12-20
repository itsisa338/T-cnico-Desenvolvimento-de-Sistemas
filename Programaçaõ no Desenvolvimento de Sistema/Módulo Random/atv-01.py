import random

print ("Seja bem-vindo ao jogo de adivinhações!")

numero_secreto = random.randint(1, 100)

while True:
    chute = int(input("chute um numero de 0 a 100: "))
    if chute == numero_secreto:
        print("Acertou, vitória!")
        break
    elif chute < numero_secreto:
        print("muito baixo, tente novamente")
    else:
        print("muito alto, tente novamente")
