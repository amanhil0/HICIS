# week1.py

name = input("Enter item name: ")
qty = float(input("Enter quantity: "))
unit = input("Enter unit (kg, g, etc): ")
category = input("Enter category: ")
price = float(input("Enter price per unit: "))
expiry = input("Enter expiry date (YYYY-MM-DD): ")

total_value = qty * price

print("\n--- ITEM DETAILS ---")
print(f"Name: {name}")
print(f"Quantity: {qty} {unit}")
print(f"Category: {category}")
print(f"Price per unit: ₹{price}")
print(f"Expiry: {expiry}")
print(f"Total value: ₹{total_value}")