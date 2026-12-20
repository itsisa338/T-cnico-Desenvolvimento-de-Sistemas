import tkinter as tk

def seleciona():
    selecionado = lista_tipo.curselection()

    if not selecionado:
        return
    categoria = lista_tipo.get(selecionado[0])
    lista_conversao.delete(0, tk.END)

    if categoria == "Distância":
        lista_conversao.insert(tk.END, "Metro => Pés")
        lista_conversao.insert(tk.END, "Centímetro => Polegada")
        lista_conversao.insert(tk.END, "Quilômetro => Milha")

    elif categoria == "Massa":
        lista_conversao.insert(tk.END, "Kilograma => Libras")
        lista_conversao.insert(tk.END, "Grama => Onça")

    elif categoria == "Volume":
        lista_conversao.insert(tk.END, "Litro => Galão")
        lista_conversao.insert(tk.END, "Mililitro => Onça")

def calcula():
    try:
        valor = float(campo_valor.get())
        selecionado = lista_conversao.curselection()

        if not selecionado:
            resultado.config(text="Selecione uma conversão")
            return
        conversao = lista_conversao.get(selecionado[0])

        if conversao == "Metro => Pés":
            resposta = valor * 3.28084

        elif conversao == "Centímetro => Polegada":
            resposta = valor / 2.54

        elif conversao == "Quilômetro => Milha":
            resposta = valor * 0.621371

        elif conversao == "Kilograma => Libras":
            resposta = valor * 2.20462

        elif conversao == "Grama => Onça":
            resposta = valor * 0.035274

        elif conversao == "Litro => Galão":
            resposta = valor * 0.264172

        elif conversao == "Mililitro => Onça":
            resposta = valor * 0.033814

        resultado.config(text=round(resposta, 2))

    except ValueError:
        resultado.config(text="Digite um valor válido")

janela = tk.Tk()

janela.title("Conversor de Unidades")
janela.geometry("500x400")

lista_tipo = tk.Listbox(janela, height=4, width=25)

lista_tipo.insert(tk.END, "Distância")
lista_tipo.insert(tk.END, "Massa")
lista_tipo.insert(tk.END, "Volume")

lista_tipo.place(x=50, y=40)

btn_seleciona = tk.Button(
    janela,
    text="Seleciona",
    command=seleciona
)

btn_seleciona.place(x=300, y=70)

lista_conversao = tk.Listbox(
    janela,
    height=5,
    width=25
)

lista_conversao.place(x=50, y=150)
campo_valor = tk.Entry(janela, width=20)
campo_valor.place(x=300, y=155)

btn_calcula = tk.Button(
    janela,
    text="Calcula",
    command=calcula
)
btn_calcula.place(x=335, y=195)

resultado = tk.Label(
    janela,
    text="",
    font=("Arial", 12)
)
resultado.place(x=350, y=240)

janela.mainloop()
