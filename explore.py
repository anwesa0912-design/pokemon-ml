import pandas as pd
df = pd.read_csv("pokemon.csv")
print(df.head())
print(df.shape)

df["total"] = df[["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]].sum(axis=1)

print(df["type1"].value_counts())
print(df.groupby("type1")[["hp", "attack", "defense", "speed"]].mean().round(1))
print(df.sort_values("total", ascending=False).head(10)[["name", "type1", "total"]])
print(df[["hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]].corr().round(2))

print(df.loc[df["speed"] > 100, ["name", "speed"]])
print(df.loc[df.groupby("type1")["speed"].idxmax()][["name", "type1", "speed"]])
print(df["type2"].isna().sum())
print(df.loc[df["type2"].isna(), ["name", "type1"]])