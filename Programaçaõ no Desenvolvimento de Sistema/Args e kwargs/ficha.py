def ficha_paciente(nome, idade, *sintomas):
    ficha = f"{nome}, {idade}\nSintomas:"

    for sintoma in sintomas:
        ficha += f"\n{sintoma}"

    return ficha
print()
print(ficha_paciente(
    "Fulano da Silva",
    "40",
    "Dor de cabeça",
    "Vista embaçada",
    "Tontura"
))
