import pandas as pd

df = pd.read_csv("pokemon.csv")

for x in df.index: 
    if df.loc[x,"Legendary"] == False:
              df.drop(x, inplace=True)
print(df.to_string())
