import pandas as pd

# Inventory dataset
data = {
    "Product": ["Product_A", "Product_B", "Product_C", "Product_D"],
    "COGS": [10000, 8000, 12000, 6000],
    "Avg_Inventory": [2000, 4000, 3000, 2000]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate Inventory Turnover
df["Inventory_Turnover"] = df["COGS"] / df["Avg_Inventory"]

# Print data
print("📦 Inventory Turnover Data:\n")
print(df)

# Fast moving product
fast_product = df.loc[df["Inventory_Turnover"].idxmax()]

# Slow moving product
slow_product = df.loc[df["Inventory_Turnover"].idxmin()]

print("\n🚀 Fast Moving Product:")
print(fast_product)

print("\n🐢 Slow Moving Product:")
print(slow_product)
