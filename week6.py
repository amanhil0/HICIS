# week6.py

class Item:
    def __init__(self, name, qty, price):
        self.name = name
        self.qty = qty
        self.price = price

    def update(self, amount):
        self.qty += amount

    def value(self):
        return self.qty * self.price

item1 = Item("Rice", 5, 50)
print(item1.value())