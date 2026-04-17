# week7.py

class Item:
    def __init__(self, name, qty):
        self.name = name
        self.qty = qty

    def consume(self, amount):
        self.qty -= amount

class Consumption:
    def __init__(self):
        self.logs = []

    def add_log(self, item, amount):
        item.consume(amount)
        self.logs.append((item.name, amount))

item = Item("Milk", 10)
c = Consumption()

c.add_log(item, 2)
print(item.qty)
print(c.logs)