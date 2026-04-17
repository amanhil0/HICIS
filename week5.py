# week5.py

inventory = {}

def add_item():
    name = input("Item: ")
    if name in inventory:
        print("Already exists")
        return
    inventory[name] = {
        "qty": float(input("Qty: ")),
        "price": float(input("Price: ")),
        "category": input("Category: ")
    }

def show():
    for k, v in inventory.items():
        print(k, v)