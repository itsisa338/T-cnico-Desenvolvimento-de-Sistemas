class Serie:


    def __init__(self, nome,genero, episodios, nota):
        self.indice = len(catalogo)
        self.nome = nome
        self.genero = genero
        self.episodios = episodios
        self.nota = nota


    def like(self):
        self.nota += 0.2
        if self.nota>5:
            self.nota = 5
    def dislike(self):
        self.nota -= 0.2
        if self.nota<0:
            self.nota = 0
   
catalogo = []
catalogo.append(Serie("The last of Us", "Terror",16,4.2))
catalogo.append(Serie("Game of Throne", "Fantasia",74,4.6))
catalogo.append(Serie("Breaking Bad", "Drama",62,4.2))
catalogo.append(Serie("Stranger things", "Terror",42,3.9))
catalogo.append(Serie("Uma Mente Excepcional", "Drama",32,3.8))


while(True):
    comando = input("""Digite a função:
    1 - Ver series por genero
    2 - Procurar serie por genero
    3 - Mostrar series favoritas
    4 - Dar like em uma serie
    5 - Cadatrar nova serie
    0 - Sair
    """)


    match comando:
        case "1":
            for serie in catalogo:
             print(f"3#{serie.indice} Nome: {serie.nome} / Genero: {serie.genero} / n° de episodios: {serie.episodios} / Nota: {serie.nota}")
        case "2":
            g = input ("Digite um genero de serie:")
            g = g.lower()
            for serie in catalogo:
                if (serie.genero.lower() == g):
                    print(f"3#{serie.indice} Nome: {serie.nome} / Genero: {serie.genero} / n° de episodios: {serie.episodios} / Nota: {serie.nota}")
        case "3":
             for serie in catalogo:
                if (serie.nota > 4 ):
                      print(f"3#{serie.indice} Nome: {serie.nome} / Genero: {serie.genero} / n° de episodios: {serie.episodios} / Nota: {serie.nota}")
        case "4":
             indice =int( input ("Digite o indice do catalogo:"))
             ld = input ("Like ou Dislike?").lower()
             if (ld == "like"):
                catalogo[indice].like()
                print("Você deu Like!!")
             elif(ld == "dislike"):
                catalogo[indice].dislike()
                print("Você deu Dislike '-'")
             else:
                print("invalido")


        case "5":
             print("Cadastrar nova série")

             nome = input("Nome da serie: ")
             genero = input("Gênero: ")
             episodios = int(input("Quantidade de episódios: "))
             nota = float(input("Nota inicial ( de 0 a 5): "))

             nova_serie = Serie(nome, genero, episodios, nota)
             catalogo.append(nova_serie)

             print("Série cadastrada com sucesso!")
        case "0":
             print("Fim do programa")
             break
        case _:
             print("Valor inválido")
