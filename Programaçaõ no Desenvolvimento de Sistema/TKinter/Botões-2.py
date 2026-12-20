import tkinter as tk

def adicionarN(x):
    global numeros
    numeros += x
    texto.config(text=numeros)

def apagar():
    global numeros 
    numeros = ""
    texto.config(text=numeros)

numeros= ""

janela = tk.Tk()
janela.geometry("200x200")

texto = tk.Button(janela,text=numeros)
texto.pack()

botao1= tk.Button(text="Adicionar1:", command=lambda:adicionarN("1"))
botao1.pack()

botao2 = tk.Button(text="Adicionar2:", command=lambda:adicionarN("2"))
botao2.pack()

botao3 = tk.Button(text="Adicionar3:", command=lambda:adicionarN("2"))
botao3.pack()

botao_apaga = tk.Button(text="Apagar", command=apagar)
botao_apaga.pack()

janela.mainloop()
