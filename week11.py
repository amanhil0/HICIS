# week11.py

import pandas as pd

data = {
    "item": ["Rice", "Milk", "Oil"],
    "category": ["Staples", "Dairy", "Cooking"],
    "price": [500, 200, 300]
}

df = pd.DataFrame(data)

print(df.groupby("category")["price"].sum())