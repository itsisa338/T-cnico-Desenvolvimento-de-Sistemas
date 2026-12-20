import tkinter as tk

def adiciona_nome():
    nome = entry_nome.get().strip()
    if nome:
        listbox.insert(tk.END, nome)
        entry_nome.delete(0,tk.END)

janela = tk.Tk()
janela.title("Entrada de dados")
janela.geometry("300x350")

entry_nome = tk.Entry(janela)
entry_nome.pack(pady=10)

btn_adiciona = tk.Button(janela, text="Adicionar", command=adiciona_nome)
btn_adiciona.pack(pady=5)

listbox = tk.Listbox(janela)
listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

janela.mainloop()
