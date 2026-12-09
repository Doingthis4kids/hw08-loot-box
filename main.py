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

if item == "Potion" or item == "Shield":
    print(f'Lucky one. You found a "{item}" and it is {gold} gold. Your total gold is {hero['gold']}.')
elif item == "Scroll" or item == "Gem":
    print(f'You found a "{item}". It must be at least {gold} gold. Your total gold is {hero['gold']}.')
elif item == "Arrow" or item == "Bone":
    print(f'Dang it, unlucky one. You found a "{item}" and it is {gold} gold. Your total gold is {hero['gold']}.')
else:
    print(f'You found a "{item}". It is rare to be honest and it is minimum {gold} gold. Your total gold is {hero['gold']}.')