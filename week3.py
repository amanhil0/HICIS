# week3.py

inventory = []

def add_item():
    name = input("Enter item: ")
    qty = float(input("Enter qty: "))
    inventory.append([name, qty])

def search_item():
    key = input("Search item: ").lower()
    for item in inventory:
        if item[0].lower() == key:
            print("Found:", item)

while True:
    print("1.Add 2.Search 3.View 4.Exit")
    ch = input()

    if ch == "1":
        add_item()
    elif ch == "2":
        search_item()
    elif ch == "3":
        print(inventory)
    else:
        break# week3.py

inventory = []

def add_item():
    name = input("Enter item: ")
    qty = float(input("Enter qty: "))
    inventory.append([name, qty])

def search_item():
    key = input("Search item: ").lower()
    for item in inventory:
        if item[0].lower() == key:
            print("Found:", item)

while True:
    print("1.Add 2.Search 3.View 4.Exit")
    ch = input()

    if ch == "1":
        add_item()
    elif ch == "2":
        search_item()
    elif ch == "3":
        print(inventory)
    else:
        break