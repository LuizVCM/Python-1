import pandas as pd

dados = {
    "product":["PS5", "GTA VI", "Bergamota"],
    "categoria":["Console", "Game", "Fruta"],
}
df = pd.read_csv("vendas.csv", encoding="utf-8")

#pega as primeiras linhas
print(df.head(2))

# pega as ultimas linhas
print(df.tail(2))

# pega as comulnas
print(df.columns)

# informações estatisticas
df.info

# 
