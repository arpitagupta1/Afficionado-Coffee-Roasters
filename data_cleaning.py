
import pandas as pd
from pathlib import Path

# Project folder location
project_folder = Path(__file__).resolve().parents[1]

# Raw dataset load
file_path = project_folder / "data" / "raw" / "transactions.csv"
df = pd.read_csv(file_path)

print("===== BEFORE CLEANING =====")
print("Dataset Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert data types
df["transaction_time"] = pd.to_datetime(
    df["transaction_time"], format="%H:%M:%S", errors="coerce"
).dt.time

df["year"] = pd.to_numeric(df["year"], errors="coerce")
df["transaction_qty"] = pd.to_numeric(
    df["transaction_qty"], errors="coerce"
)
df["unit_price"] = pd.to_numeric(
    df["unit_price"], errors="coerce"
)

# Calculate total sales
df["total_sales"] = df["transaction_qty"] * df["unit_price"]

# Extract hour from transaction time
df["hour"] = pd.to_datetime(
    df["transaction_time"].astype(str), format="%H:%M:%S", errors="coerce"
).dt.hour

# Create time period
def get_time_period(hour):
    if pd.isna(hour):
        return "Unknown"
    elif 5 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 17:
        return "Afternoon"
    elif 17 <= hour < 21:
        return "Evening"
    else:
        return "Night"

df["time_period"] = df["hour"].apply(get_time_period)

# Save cleaned dataset
output_folder = project_folder / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "cleaned_transactions.csv"
df.to_csv(output_file, index=False)

print("\n===== AFTER CLEANING =====")
print("Final Dataset Shape:", df.shape)
print("Total Sales:", round(df["total_sales"].sum(), 2))
print("Cleaned file saved at:", output_file)
print("\nCleaning completed successfully!")

