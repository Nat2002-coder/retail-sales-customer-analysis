import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Display dataset information
print("\n--- DATASET OVERVIEW ---")
print("Shape:", df.shape)

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- SUMMARY STATISTICS ---")
print(df.describe())

print("\n--- UNIQUE CUSTOMERS ---")
print(df["Customer_ID"].nunique())

print("\n--- UNIQUE PRODUCTS ---")
print(df["Product"].nunique())

# SALES BY CATEGORY
print("\n--- SALES BY CATEGORY ---")
category_sales = df.groupby("Category")["Total_Sales"].sum().sort_values(ascending=False)
print(category_sales)

# TOP 10 BEST-SELLING PRODUCTS BY REVENUE
print("\n--- TOP 10 PRODUCTS BY REVENUE ---")
product_sales = df.groupby("Product")["Total_Sales"].sum().sort_values(ascending=False)
print(product_sales.head(10))

# TOP 10 CUSTOMERS BY SPENDING
print("\n--- TOP 10 CUSTOMERS BY SPENDING ---")
customer_sales = df.groupby("Customer_ID")["Total_Sales"].sum().sort_values(ascending=False)
print(customer_sales.head(10))

import matplotlib.pyplot as plt

# Revenue by category
category_sales.plot(kind="bar", figsize=(9, 5))

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("sales_by_category.png")
plt.show()

# Top 10 products by revenue
product_sales.head(10).sort_values().plot(
    kind="barh",
    figsize=(9, 5)
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Total Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()

plt.savefig("top_10_products.png")
plt.show()

# Monthly sales trends
df["Month"] = df["Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Total_Sales"].sum()

monthly_sales.plot(
    kind="line",
    figsize=(10, 5),
    marker="o"
)

plt.title("Monthly Sales Trends - 2025")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("monthly_sales_trends.png")
plt.show()

# Customer behaviour analysis

customer_analysis = df.groupby("Customer_ID").agg(
    Total_Transactions=("Transaction_ID", "count"),
    Total_Spending=("Total_Sales", "sum"),
    Average_Order_Value=("Total_Sales", "mean")
)

print("\n--- CUSTOMER BEHAVIOUR ANALYSIS ---")
print(customer_analysis.head(10))

print("\n--- TOP 10 CUSTOMERS BY TOTAL SPENDING ---")
print(customer_analysis.sort_values(
    by="Total_Spending",
    ascending=False
).head(10))

# RFM CUSTOMER ANALYSIS

reference_date = df["Date"].max() + pd.Timedelta(days=1)

rfm = df.groupby("Customer_ID").agg(
    Recency=("Date", lambda x: (reference_date - x.max()).days),
    Frequency=("Transaction_ID", "count"),
    Monetary=("Total_Sales", "sum")
)

print("\n--- RFM CUSTOMER ANALYSIS ---")
print(rfm.head(10))

# RFM CUSTOMER SEGMENTATION

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

rfm["RFM_Score"] = (
    rfm["R_Score"].astype(int) +
    rfm["F_Score"].astype(int) +
    rfm["M_Score"].astype(int)
)

def segment_customer(score):
    if score >= 10:
        return "High Value"
    elif score >= 7:
        return "Potential Loyal"
    elif score >= 5:
        return "Needs Attention"
    else:
        return "At Risk"

rfm["Segment"] = rfm["RFM_Score"].apply(segment_customer)

print("\n--- CUSTOMER SEGMENTS ---")
print(rfm["Segment"].value_counts())

print("\n--- CUSTOMER SEGMENT DETAILS ---")
print(rfm.head(15))

# Customer segment visualisation

segment_counts = rfm["Segment"].value_counts()

segment_counts.plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Customer Segmentation Using RFM Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=20)
plt.tight_layout()

plt.savefig("customer_segments.png")
plt.show()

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

print("\n--- TOP 10 CUSTOMERS BY MONETARY VALUE ---")
print(rfm.sort_values(
    by="Monetary",
    ascending=False
).head(10))