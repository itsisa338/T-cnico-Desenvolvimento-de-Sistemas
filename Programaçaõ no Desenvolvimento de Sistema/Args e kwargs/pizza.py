def pedido_pizza(tamanho, *ingredientes, **endereco):
    print("Tamanho da pizza:", tamanho)

    print("Ingredientes:")
    for ingrediente in ingredientes:
        print(ingrediente)

    print("\nEndereço de entrega:")
    print()
    print("Rua:", endereco["rua"])
    print("Número:", endereco["numero"])
    print("Bairro:", endereco["bairro"])

pedido_pizza(
    "Grande",
    "Calabresa",
    "Mussarela",
    "Mita cebola",
    rua = "Agostinho Mathias"
    numero = "66",
    bairro = "Neves"

)
