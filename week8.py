# week8.py

import json
import csv

inventory = {"Rice": {"qty": 5, "price": 50}}

# Save JSON
with open("inventory.json", "w") as f:
    json.dump(inventory, f)

# Load JSON
with open("inventory.json") as f:
    data = json.load(f)

# Save CSV
with open("log.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["item", "qty"])
    writer.writerow(["Rice", 2])