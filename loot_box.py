import random
def open_box():
    item =random.choice(["Potion","Scroll","Gem","Sword","Arrow", "Bone", "Shield"])
    if item == "Potion" or item == "Shield":
        gold =random.randint(20,70)
    elif item == "Scroll" or item == "Gem":
        gold =random.randint(60,100)
    elif item == "Arrow" or item == "Bone":
        gold =random.randint(3,20)
    else:
        gold =random.randint(25,85)
    return gold, item
if __name__ == "__main__":
    print("Test: ", open_box())
