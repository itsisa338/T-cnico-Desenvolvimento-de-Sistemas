import tkinter as tk

def clicado():
    global texto_principal
    texto_principal += "a"
    texto.config(text=texto_principal)

texto_principal = "Batata"

janela = tk.Tk()
janela.geometry("200x200")

texto = tk.Label(janela, text=texto_principal)
texto.pack()

botao = tk.Button(janela, text="Clique aqui para +a!", command=clicado)
botao.pack()

janela.mainloop()
