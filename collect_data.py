import time
import requests
import pandas as pd

rows = []
for i in range(1, 152):
    data = requests.get(f"https://pokeapi.co/api/v2/pokemon/{i}").json()
    stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}
    types = [t["type"]["name"] for t in data["types"]]
    rows.append({
        "name": data["name"],
        "type1": types[0],
        "type2": types[1] if len(types) > 1 else "",
        "hp": stats["hp"],
        "attack": stats["attack"],
        "defense": stats["defense"],
        "sp_attack": stats["special-attack"],
        "sp_defense": stats["special-defense"],
        "speed": stats["speed"],
    })
    time.sleep(0.1)

df = pd.DataFrame(rows)
df.to_csv("pokemon.csv", index=False)
