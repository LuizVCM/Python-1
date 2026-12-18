import pandas as pd

vendas = [
    {"jogo": "Elden Ring", "categoria": "RPG", "quantidade": 5, "preco": 249.90},
    {"jogo": "Minecraft", "categoria": "Sandbox", "quantidade": 12, "preco": 99.90},
    {"jogo": "Resident Evil 4", "categoria": "Terror", "quantidade": 4, "preco": 199.90},
    {"jogo": "Baldur's Gate 3", "categoria": "RPG", "quantidade": 7, "preco": 199.90},
    {"jogo": "EA Sports FC", "categoria": "Esporte", "quantidade": 8, "preco": 299.90},
    {"jogo": "Terraria", "categoria": "Sandbox", "quantidade": 15, "preco": 29.90},
    {"jogo": "Dark Souls III", "categoria": "RPG", "quantidade": 3, "preco": 159.90},
    {"jogo": "Silent Hill 2", "categoria": "Terror", "quantidade": 6, "preco": 249.90},
    {"jogo": "Stardew Valley", "categoria": "Simulacao", "quantidade": 10, "preco": 24.90},
    {"jogo": "Cyberpunk 2077", "categoria": "RPG", "quantidade": 9, "preco": 199.90},
    {"jogo": "Forza Horizon 5", "categoria": "Corrida", "quantidade": 4, "preco": 249.90},
    {"jogo": "Hades", "categoria": "Roguelike", "quantidade": 11, "preco": 73.90}
]

df = pd.DataFrame(vendas)

# Exercício 01
print(len(df))
print(df.loc[0, "jogo"], df.loc[0, "preco"])
df.loc[len(df)] = ["God of War Ragnarök", "Acao", 6, 249.90]
df.loc[df["jogo"] == "Minecraft", "preco"] = 89.90
nomes = df["jogo"].tolist()
print(nomes)
print("-------------------------------------\n\n\n")
# Exercício 02
df_rpg = df[df["categoria"] == "RPG"]
df_baratos = df[df["preco"] < 100]
df_populares = df[df["quantidade"] >= 10]
df_rpg_caros = df[(df["categoria"] == "RPG") & (df["preco"] > 180)]

print("RPG:")
print(df_rpg)
print("Preço < 100:")
print(df_baratos)
print("Pelo menos 10 unidades:")
print(df_populares)
print("RPG com preço > 180:")
print(df_rpg_caros)
print("-------------------------------------\n\n\n")

# Exercício 03
df["faturamento"] = df["quantidade"] * df["preco"]
print(df[["jogo", "faturamento"]])
print("-------------------------------------\n\n\n")

# Exercício 04
relatorio = {
    "total_unidades": df["quantidade"].sum(),
    "media_unidades": df["quantidade"].mean(),
    "faturamento_total": df["faturamento"].sum(),
    "faturamento_medio": df["faturamento"].mean(),
    "jogo_mais_vendido": df.loc[df["quantidade"].idxmax(), "jogo"],
    "jogo_maior_faturamento": df.loc[df["faturamento"].idxmax(), "jogo"]
}
print(relatorio)
print("-------------------------------------\n\n\n")

# 5 extra
categoria = input("Categoria: ")
resultado = df[df["categoria"].str.lower() == categoria.lower()]


if resultado.empty:
    print("Nenhum jogo encontrado.")
else:
    print(resultado)
    print(resultado["quantidade"].sum())
    print(resultado["faturamento"].sum())
