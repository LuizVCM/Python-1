import pandas as pd

df = pd.read_csv("vendas.csv", encoding="utf-8")
df["categoria"] = df["categoria"]
df["valor_total"] = df["quantidade"] * df["preco_unitario"]
print("\n\n")
# 1
print(df.head(3))
print("Quantidade de registros:", len(df))
print("Colunas:", df.columns)
print("Produtos diferentes:", df["produto"].nunique())
print("\n\n\n")
# 2

print(df[["produto", "valor_total"]])
print("\n\n\n")
# 3
acima_20 = df[df["valor_total"] > 20]
print(acima_20)
print(df[df["produto"] == "Caneta"])
print("\n\n\n")

#4
print(df.groupby("produto")["quantidade"].sum().sort_values(ascending=False))
print("\n\n\n")

#5
cat_limpa = df["categoria"].fillna("Não informada").replace("", "Não informada")
print(df.groupby(cat_limpa)["valor_total"].sum())
print("\n\n\n")

#6

acima_20.to_csv("vendas_acima_20.csv", index=False, encoding="utf-8-sig")
print(acima_20)

