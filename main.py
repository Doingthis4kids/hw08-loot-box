import json
from datetime import datetime
import loot_box
try:
    with open("save.json", "r") as f:
        hero =json.load(f)
except FileNotFoundError:
    hero = {"gold": 0, "bag": [], "last_opened": ""}
gold, item= loot_box.open_box()
hero["gold"] += gold
hero["bag"].append(item)
now = datetime.now()
hero["last_opened"] =now.strftime("%Y-%m-%d %H:%M")

with open("save.json", "w") as f:
    json.dump(hero,f,indent=4)

print(f"{item} + {gold} gold. Total: {hero['gold']}")