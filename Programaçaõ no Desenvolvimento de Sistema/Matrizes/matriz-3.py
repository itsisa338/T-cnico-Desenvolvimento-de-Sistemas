matriz = []

qtdLinhas = int(input("Digite a qtd de linhas: ")) 
qtdColunas = int(input("Digite a qtd de colunas: ")) 

for i in range(qtdLinhas):
    linha = []
    for j in range (qtdColunas):
        n = int(input("Digite um valor:"))
        linha.append(n)
    matriz.append(linha)
 
for x in matriz:
    print(x)
