# week4.py

inventory = []

def add_item(name, qty):
    inventory.append({"name": name, "qty": qty})

def update_item(name, qty):
    for item in inventory:
        if item["name"] == name:
            item["qty"] = qty

def delete_item(name):
    global inventory
    inventory = [i for i in inventory if i["name"] != name]

def show():
    for item in inventory:
        print(item)