import tkinter as tk

def adicionarN(x):
    global numeros
    numeros += str(x)
    texto.config(text=numeros)

def apagar():
    global numeros 
    numeros = ""
    texto.config(text=numeros)

def calcular():
    global numeros
    try:
        resultado = eval(numeros)
        numeros = str (resultado)
        texto.config(text=numeros)
    except:
        numeros = ""
        texto.config(text="Erro")

numeros= ""

janela = tk.Tk()
janela.geometry("300x400")

texto = tk.Label(janela,text=numeros, font=("Arial",20))
texto.grid(row=0,column=0,columnspan=5)

numeros_botoes = [7, 8, 9, 4, 5, 6, 1, 2, 3, 0]

for i in range(len(numeros_botoes)):
    botao1 = tk.Button(
        janela,
        text=numeros_botoes[i],
        command=lambda t=numeros_botoes[i]: adicionarN(t)
    )

    if numeros_botoes[i] == 0: botao1.grid(row=4, column=1)
    else:
        pass
        botao1.grid(row=i//3 + 1, column=i%3)



botao_mais = tk.Button(janela,text="+", command=lambda: adicionarN("+"))
botao_mais.grid(row=1,column=3,padx=5)
botao_menos = tk.Button(janela,text="-", command=lambda: adicionarN("-"))
botao_menos.grid(row=2, column=3,padx=5)
botao_vezes = tk.Button(janela, text="*", command=lambda: adicionarN("*"))
botao_vezes.grid(row=3, column=3,padx=5)
botao_dividir = tk.Button(janela, text="/", command=lambda: adicionarN("/"))
botao_dividir.grid(row=4, column=3,padx=5)
botao_igual = tk.Button(janela, text="=", command=calcular)
botao_igual.grid(row=5, column=3)
botao_apaga = tk.Button(text="C", command=apagar)
botao_apaga.grid(row=6, column=3,padx=5)


janela.mainloop()
