import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("anime.csv")
df = df.dropna(subset=["score"])

for c in ["episodes", "members", "popularity", "year"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna()

X = df[["episodes", "members", "popularity", "year"]]
y = df["score"]

modelo = LinearRegression().fit(X, y)

print(" PREVISÃO DE SCORE \n")

while True:
    try:
        entrada = input("Episódios (ou 'sair'): ").strip()
        if entrada.lower() == "sair":
            break
        episodes = float(entrada)
        members = float(input("Membros: ").strip())
        popularity = float(input("Popularidade: ").strip())
        year = float(input("Ano: ").strip())

        novo = pd.DataFrame([{
            "episodes": episodes,
            "members": members,
            "popularity": popularity,
            "year": year,
        }])

        nota = modelo.predict(novo)[0]
        nota = max(1.0, min(10.0, nota))

        print(f"\n>>> Score previsto: {nota:.2f}\n")

    except ValueError:
        print("[erro] Digite apenas números.\n")
    except KeyboardInterrupt:
        break
