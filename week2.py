# week2.py

inventory = []

while True:
    print("\n1. Add Item\n2. View Inventory\n3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Item name: ")
        qty = float(input("Quantity: "))
        inventory.append((name, qty))

    elif choice == "2":
        for item in inventory:
            print(item)

    elif choice == "3":
        break

    else:
        print("Invalid choice")# week2.py

inventory = []

while True:
    print("\n1. Add Item\n2. View Inventory\n3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Item name: ")
        qty = float(input("Quantity: "))
        inventory.append((name, qty))

    elif choice == "2":
        for item in inventory:
            print(item)

    elif choice == "3":
        break

    else:
        print("Invalid choice")