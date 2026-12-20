matriz = []

qtdLinhas = int(input("Digite a qtd de linhas: ")) 
qtdColunas = int(input("Digite a qtd de colunas: ")) 

for i in range(qtdLinhas):
    linha = []
    for j in range (qtdColunas):
        if j == i:
            linha.append(1)
        else:
            linha.append(0)
    matriz.append(linha)
 
for x in matriz:
    print(x)
