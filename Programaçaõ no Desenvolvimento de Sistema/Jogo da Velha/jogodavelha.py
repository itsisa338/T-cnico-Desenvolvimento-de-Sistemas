import random

tabuleiro = []

chuteLinha = [1, 2, 3]
chuteColuna = [1, 2, 3]

def mostraTabuleiro():
    for i in range(3):
        print(tabuleiro[i][0] + " | " + tabuleiro[i][1] + " | " + tabuleiro[i][2])
        if (i != 2):
            print("—"*9)


def verificarEspaco(linha, coluna):
    return tabuleiro[linha][coluna] == " "
    

for i in range(3):
    linha = []
    for j in range(3):
        linha.append(" ")
    tabuleiro.append(linha)

jogadas = 0
while (jogadas < 9):
    while True:
        mostraTabuleiro()

        chuteL = int(input("Digite a linha: "))-1
        chuteC = int(input("Digite a coluna: "))-1
        print()

        if verificarEspaco(chuteL, chuteC):
            tabuleiro[chuteL][chuteC] = "X"
            jogadas += 1
            break
        else:
            print("Posição inválida.")
            continue

    if jogadas == 9:
        break

    while True:
        mostraTabuleiro()

        chuteR = (random.choice(chuteLinha))-1
        chuteK = (random.choice(chuteColuna))-1
        print()

        if verificarEspaco(chuteR, chuteK):
            tabuleiro[chuteR][chuteK] = "O"
            jogadas += 1
            break
        else:
            print("Posição inválida.")
            continue
