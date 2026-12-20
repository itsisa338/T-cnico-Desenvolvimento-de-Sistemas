with open ("pokemon.csv","r") as f:
     texto = f.read()

linhas = texto.splitlines()

matriz=[]
for l in linhas:
    pato = l.split(",")
    matriz.append(pato)

cont=0
cont2=0
for i in range(len(matriz)):
     if (matriz[i][3]== ""):
          cont+=1
     else:
          cont2+=1

print ( "Apenas um tipo:",cont, "Dois tipos:", cont2)
