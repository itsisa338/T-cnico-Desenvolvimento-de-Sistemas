import random 

with open("palavras.txt", "r", encoding="utf-8") as arquivo: 
    conteudo = arquivo.read()
lista_palavras = conteudo.splitlines()

palavra = random.choice(lista_palavras).lower()

letras_descobertas = []
for letra in palavra:
  letras_descobertas.append("-")

tentativas = 5
letras_usadas = []

while True:
    print("\nPalavra: ", end="")
    for i in letras_descobertas:
        print(i, end=" ")
    
    print("\nLetras usadas: ", letras_usadas)
    chute = input("Digite uma letra: ").lower()

    if len(chute) != 1:
        print("Digite apenas UMA letra:")
        continue

    elif not chute.isalpha():
        print("Digite apenas letras!")
        continue

    elif chute in letras_usadas:
        print("Você já tentou essa letra: ")
        continue

    letras_usadas.append(chute)
    if chute in palavra:
        print("Acertou!")
    else: 
        print("Errou!")
        tentativas -= 1

    for i in range(len(palavra)):
        if palavra[i] == chute:
            letras_descobertas [i] = chute

    if "-" not in letras_descobertas:
        print("\nParabéns! Você venceu!")
        print("Palavra:" , palavra)
        break

    if tentativas == 0:
        print("\nVocê perdeu!")
        print("A palavra era:", palavra)
        break
