import pandas as pd
import numpy as np

np.random.seed(42)

products = {
    "Electronics": ["Headphones", "Mouse", "Keyboard", "Monitor"],
    "Clothing": ["T-shirt", "Jeans", "Jacket", "Sneakers"],
    "Groceries": ["Rice", "Cooking Oil", "Sugar", "Milk"],
    "Home": ["Blender", "Kettle", "Lamp", "Toaster"]
}

prices = {
    "Headphones": 35, "Mouse": 15, "Keyboard": 25,
    "Monitor": 180, "T-shirt": 12, "Jeans": 30,
    "Jacket": 55, "Sneakers": 65, "Rice": 8,
    "Cooking Oil": 6, "Sugar": 4, "Milk": 3,
    "Blender": 40, "Kettle": 22, "Lamp": 18,
    "Toaster": 28
}

rows = []

for i in range(1000):
    category = np.random.choice(list(products.keys()))
    product = np.random.choice(products[category])
    quantity = np.random.randint(1, 6)

    rows.append({
        "Transaction_ID": f"T{i+1:04d}",
        "Customer_ID": f"C{np.random.randint(1, 201):03d}",
        "Date": pd.Timestamp("2025-01-01") +
                pd.Timedelta(days=int(np.random.randint(0, 365))),
        "Category": category,
        "Product": product,
        "Quantity": quantity,
        "Unit_Price": prices[product]
    })

df = pd.DataFrame(rows)

df["Total_Sales"] = df["Quantity"] * df["Unit_Price"]

df.to_csv("sales_data.csv", index=False)

print("Dataset generated successfully!")
print("Total transactions:", len(df))
print(df.head())