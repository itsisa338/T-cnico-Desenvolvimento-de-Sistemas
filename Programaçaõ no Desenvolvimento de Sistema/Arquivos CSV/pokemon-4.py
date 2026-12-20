with open ("pokemon.csv","r") as f:
     texto = f.read()

linhas = texto.splitlines()

matriz=[]
for l in linhas:
    pato = l.split(",")
    matriz.append(pato)


hp = int(input("Digite um valor de HP: "))
for i in range(len(matriz)):
  if matriz[i][5] != "HP":
     if (int(matriz[i][5]) >  hp):
        print (matriz[i][1],"  hp: ",matriz[i][5])
