import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("Medidas.csv")

X = df[["Altura"]]
y = df["Peso"]

modelo = LinearRegression()

modelo.fit(X.values, y)

resultado = modelo.predict([[180]])
print(resultado)
