import tkinter as tk 

fontePadrão = ["Helvetica",15, "bold"]

janela = tk.Tk()
janela.geometry("250x150")

texto1 = tk.Label(janela,
                text="Olá Mundo",
                bg="blue",
                fg="lightblue",
                font=fontePadrão,
                padx=10,
                pady=30,
                bd=5,
                relief="solid")

texto1.pack()

texto2 = tk.Label(janela,
                  text="texto 2",
                  bg="gray",
                  fg="white",
                  font= ["Helvetica",30, "underline"],
                  padx=10,
                  pady=20)

texto2.pack()

texto3 = tk.Label(janela,
                  text="Olá!",
                  bg="white",
                  fg="black",
                  font= ["Helvetica",8, "underline"],
                  padx=200,
                  pady=10,
                  bd=3,
                  relief="solid")

texto3.pack()

texto4 = tk.Label(janela,
                  text="UAU que legal, legal demais",
                  bg="black",
                  fg="green",
                  font= ["Times New Roman",12, "italic"],
                  padx=10,
                  pady=200,
                  bd=25,
                  relief="groove")

texto4.pack()

texto5 = tk.Label(janela,
                  text="Este é o fim do programa",
                  bg="red",
                  fg="lightblue",
                  font= ["Helvetica",17, "underline"],
                  padx=90,
                  pady=20,
                  bd=4,
                  relief="solid")

texto5.pack()
janela.mainloop()
