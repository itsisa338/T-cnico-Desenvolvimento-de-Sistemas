import pandas as pd

df = pd.read_csv("pokemon.csv")

for x in df.index: 
    if df.loc[x,"Type 1"] != "Grass" and df.loc[x,"Type 2"] != "Grass"  :
              df.drop(x, inplace=True)
print(df.to_string())
