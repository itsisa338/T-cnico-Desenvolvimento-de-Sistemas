def faz_media(*valores):
    if len(valores) == 0:
        print("Resultado: 0")
    else:
        media = sum(valores) / len(valores)
        print("Resultado:", media)

faz_media(9,5,7)
faz_media(150,51)
faz_media()
print()
