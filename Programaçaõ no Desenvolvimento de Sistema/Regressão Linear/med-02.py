import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("Medidas.csv")

X_altura = df[["Altura"]]
y_peso = df["Peso"]

X_peso = df[["Peso"]]
y_altura = df["Altura"]

tamanhoTreino = int(len(df) * 0.9)

X_altura_treino = X_altura[:tamanhoTreino]
y_peso_treino = y_peso[:tamanhoTreino]

X_peso_treino = X_peso[:tamanhoTreino]
y_altura_treino = y_altura[:tamanhoTreino]

modelo_peso = LinearRegression()
modelo_altura = LinearRegression()

modelo_peso.fit(X_altura_treino.values, y_peso_treino)
modelo_altura.fit(X_peso_treino.values, y_altura_treino)

print("SISTEMA DE PREVISÃO")
print("1 - Digitar a altura para prever o peso")
print("2 - Digitar o peso para prever a altura")

opcao = input("Escolha uma opção: ")

if opcao == "1":
    altura = float(input("Digite a altura em metros: "))
    previsao = modelo_peso.predict([[altura]])
    print("Peso previsto:", previsao[0], "kg")

elif opcao == "2":
    peso = float(input("Digite o peso em kg: "))
    previsao = modelo_altura.predict([[peso]])
    print("Altura prevista:", previsao[0], "metros")

else:
    print("Opção inválida!")
