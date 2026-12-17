import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# Load basket dataset
df = pd.read_csv("basket_sales_data.csv")

# Create transaction-product matrix
basket = df.pivot_table(
    index="Transaction_ID",
    columns="Product",
    values="Quantity",
    aggfunc="sum",
    fill_value=0
)

# Convert quantities into 0 and 1
basket = basket.map(lambda x: 1 if x > 0 else 0)

print("\n--- TRANSACTION-PRODUCT MATRIX ---")
print(basket.head())

# Identify frequently purchased product combinations
frequent_itemsets = apriori(
    basket.astype(bool),
    min_support=0.03,
    use_colnames=True
)

print("\n--- FREQUENT ITEMSETS ---")
print(frequent_itemsets.sort_values(
    by="support",
    ascending=False
))

# Generate association rules
rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.1
)

print("\n--- ASSOCIATION RULES ---")
print(rules[[
    "antecedents",
    "consequents",
    "support",
    "confidence",
    "lift"
]].sort_values(by="lift", ascending=False))

# Save results
frequent_itemsets.to_csv("frequent_itemsets.csv", index=False)
rules.to_csv("association_rules.csv", index=False)

print("\nAnalysis completed successfully!")

import matplotlib.pyplot as plt

# Top 10 product associations
top_rules = rules.sort_values(
    by="lift",
    ascending=False
).head(10).copy()

top_rules["Rule"] = top_rules.apply(
    lambda row: (
        ", ".join(row["antecedents"])
        + " → "
        + ", ".join(row["consequents"])
    ),
    axis=1
)

top_rules.plot(
    x="Rule",
    y="lift",
    kind="barh",
    figsize=(10, 6),
    legend=False
)

plt.title("Top 10 Product Associations by Lift")
plt.xlabel("Lift")
plt.ylabel("Product Association")
plt.tight_layout()

plt.savefig("market_basket_associations.png")
plt.show()