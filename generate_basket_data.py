import pandas as pd
import random

random.seed(42)

products = {
    "Electronics": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"],
    "Clothing": ["Jeans", "Jacket", "Sneakers", "T-shirt"],
    "Home": ["Blender", "Toaster", "Kettle"],
    "Groceries": ["Milk", "Bread", "Sugar", "Rice"]
}

prices = {
    "Laptop": 900,
    "Mouse": 20,
    "Keyboard": 45,
    "Monitor": 200,
    "Headphones": 80,
    "Jeans": 45,
    "Jacket": 85,
    "Sneakers": 65,
    "T-shirt": 20,
    "Blender": 40,
    "Toaster": 28,
    "Kettle": 25,
    "Milk": 3,
    "Bread": 2,
    "Sugar": 4,
    "Rice": 10
}

transactions = []

for i in range(1, 501):
    basket_size = random.randint(2, 4)
    selected_products = random.sample(list(prices.keys()), basket_size)

    for product in selected_products:
        quantity = random.randint(1, 3)

        transactions.append({
            "Transaction_ID": f"T{i:04d}",
            "Product": product,
            "Quantity": quantity,
            "Unit_Price": prices[product],
            "Total_Sales": quantity * prices[product]
        })

df = pd.DataFrame(transactions)

df.to_csv("basket_sales_data.csv", index=False)

print("Basket dataset generated successfully!")
print("Total transactions:", df["Transaction_ID"].nunique())
print("Total product records:", len(df))
print(df.head(10))