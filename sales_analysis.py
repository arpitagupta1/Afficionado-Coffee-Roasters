
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project folder
project_folder = Path(__file__).resolve().parents[1]

# Load cleaned dataset
file_path = project_folder / "data" / "processed" / "cleaned_transactions.csv"
df = pd.read_csv(file_path)

# Output folders
charts_folder = project_folder / "reports" / "charts"
processed_folder = project_folder / "data" / "processed"

charts_folder.mkdir(parents=True, exist_ok=True)

print("===== SALES ANALYSIS =====")

# 1. Hour-wise sales
hourly_sales = df.groupby("hour")["total_sales"].sum().sort_index()

print("\n1. HOUR-WISE SALES")
print(hourly_sales)

# 2. Time-period sales
period_sales = df.groupby("time_period")["total_sales"].sum().sort_values(
    ascending=False
)

print("\n2. TIME PERIOD SALES")
print(period_sales)

# 3. Category-wise sales
category_sales = df.groupby("product_category")["total_sales"].sum().sort_values(
    ascending=False
)

print("\n3. CATEGORY-WISE SALES")
print(category_sales)

# 4. Store-wise sales
store_sales = df.groupby("store_location")["total_sales"].sum().sort_values(
    ascending=False
)

print("\n4. STORE-WISE SALES")
print(store_sales)

# 5. Top 10 products
product_sales = df.groupby("product_detail")["total_sales"].sum().sort_values(
    ascending=False
).head(10)

print("\n5. TOP 10 PRODUCTS")
print(product_sales)

# Save analysis tables
hourly_sales.to_csv(processed_folder / "hourly_sales.csv")
period_sales.to_csv(processed_folder / "time_period_sales.csv")
category_sales.to_csv(processed_folder / "category_sales.csv")
store_sales.to_csv(processed_folder / "store_sales.csv")
product_sales.to_csv(processed_folder / "top_10_products.csv")

# Chart 1: Hourly sales
plt.figure(figsize=(10, 5))
hourly_sales.plot(kind="line", marker="o")
plt.title("Hourly Sales Trend")
plt.xlabel("Hour of Day")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig(charts_folder / "hourly_sales.png")
plt.close()

# Chart 2: Time period sales
plt.figure(figsize=(8, 5))
period_sales.plot(kind="bar")
plt.title("Sales by Time Period")
plt.xlabel("Time Period")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(charts_folder / "time_period_sales.png")
plt.close()

# Chart 3: Category sales
plt.figure(figsize=(10, 5))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(charts_folder / "category_sales.png")
plt.close()

# Chart 4: Store sales
plt.figure(figsize=(8, 5))
store_sales.plot(kind="bar")
plt.title("Store-wise Sales")
plt.xlabel("Store Location")
plt.ylabel("Total Sales")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(charts_folder / "store_sales.png")
plt.close()

print("\n===== ANALYSIS COMPLETED SUCCESSFULLY =====")
print("Analysis tables saved in data/processed")
print("Charts saved in reports/charts")


