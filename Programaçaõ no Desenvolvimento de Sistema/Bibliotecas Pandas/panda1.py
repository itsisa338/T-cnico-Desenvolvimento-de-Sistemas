import pandas as pd

df= pd.read_csv("pokemon.csv")
x = df[["HP", "Defense"]]
y = df["Attack"]

print(x, y)
