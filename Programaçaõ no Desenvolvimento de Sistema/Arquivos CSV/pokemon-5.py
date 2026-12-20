with open ("pokemon.csv","r") as f:
     texto = f.read()

linhas = texto.splitlines()

matriz=[]
for l in linhas:
    pato = l.split(",")
    matriz.append(pato)


tipo = input("Digite um tipo de pokemon: ")
h=0
a=0
d=0
spa=0
spd=0
s=0
cont=0
for i in range(len(matriz)):
    if(matriz[i][2]==tipo or  matriz[i][3]== tipo):
        h+=int(matriz[i][5])
        a+=int(matriz[i][6])
        d+=int(matriz[i][7])
        spa+=int(matriz[i][8])
        spd+=int(matriz[i][9])
        s+=int(matriz[i][10])
        cont+=1

mediaH=h/cont
mediaA=a/cont
mediaD=d/cont
mediaSpa=spa/cont
mediaSpd=spd/cont
mediaS=s/cont

print ("Média de HP:", mediaH, "Média de Attack:", mediaA,"Média de Defense:", mediaD, "Média de Sp. Atk", mediaSpa, "Média de Sp. Def:", mediaSpd,"Médi de Speed:", mediaS)
