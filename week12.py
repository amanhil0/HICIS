# week12.py

import matplotlib.pyplot as plt

items = ["Rice", "Milk", "Oil"]
spending = [500, 200, 300]

plt.bar(items, spending)
plt.title("Category Spending")
plt.show()

# Suggestion logic
if spending[0] > 400:
    print("Restock Rice soon")