with open ("pokemon.csv","r") as f:
     texto = f.read()

linhas = texto.splitlines()

matriz=[]
for l in linhas:
    pato = l.split(",")
    matriz.append(pato)

print(matriz[11][2])
