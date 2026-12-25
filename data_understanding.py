
import pandas as pd
from pathlib import Path

# Project folder ka path
project_folder = Path(__file__).resolve().parents[1]

# CSV file ka path
file_path = project_folder / "data" / "raw" / "transactions.csv"

# Dataset load
df = pd.read_csv(file_path)

print("\n===== DATASET OVERVIEW =====")

print("\nDataset Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\n===== ANALYSIS COMPLETED =====")

