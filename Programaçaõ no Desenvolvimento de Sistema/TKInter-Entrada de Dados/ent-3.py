import tkinter as tk

def adicionar_nome():
    nome = entry_nome.get().strip()
    if nome:
        listbox.insert(tk.END, nome)
        entry_nome.delete(0, tk.END)

def remover_nome():
    selecionados = listbox.curselection()
    for index in reversed(selecionados):
        listbox.delete(index)

janela = tk.Tk()
janela.title("Entrada de dados")
janela.geometry("300x350")

entry_nome = tk.Entry(janela)
entry_nome.pack(pady=10)

btn_adicionar = tk.Button(janela, text="Adicionar", command=adicionar_nome)
btn_adicionar.pack(pady=5)

listbox = tk.Listbox(janela, selectmode=tk.MULTIPLE)
listbox.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

btn_remover = tk.Button(janela, text="Remover", command=remover_nome)
btn_remover.pack(pady=5)

janela.mainloop()
