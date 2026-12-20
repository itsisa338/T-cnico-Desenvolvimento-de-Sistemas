import random

opcoes = ["pedra", "papel", "tesoura"]

usuario_pontos = 0
computador_pontos = 0

while usuario_pontos < 3 and computador_pontos < 3:
    while True:
        usuario = input("Escolha pedra, papel ou tesoura: ").lower()
        if usuario in opcoes:
            break
        print("Opção inválida, refaça sua jogada")

    computador = random.choice(opcoes)
    print("Computador escolheu:", computador)

    if(usuario == computador):
        print("Empate!")
    elif(usuario == "pedra" and computador == "tesoura") or (usuario == "tesoura" and computador == "papel") or (usuario == "papel" and computador == "pedra"):
        print("Você ganhou a rodada!")
        usuario_pontos = usuario_pontos + 1
    else:
        print("Computador ganhou a rodada!")
        computador_pontos = computador_pontos + 1

    print("Placar: Você", usuario_pontos, "x", computador_pontos, "Computador")

if usuario_pontos > computador_pontos:
    print("Você venceu a melhor de 3!")
else:
    print("O computador venceu!")
