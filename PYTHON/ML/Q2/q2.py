# Import required libraries
from pathlib import Path
import pandas as pd

# Set path to the current folder
folder = Path(__file__).parent

# Load CSV and Excel datasets using Pandas
csv_data = pd.read_csv(folder / "student.csv")
excel_data = pd.read_excel(folder / "student.xlsx")

# Explore both datasets using a simple loop
for name, data in [("CSV DATASET (student.csv)", csv_data), ("EXCEL DATASET (student.xlsx)", excel_data)]:
    print(f"\n===== {name} =====")
    print("First 5 Rows:\n", data.head())
    print("\nShape (Rows, Columns):", data.shape)
    print("Column Names:", list(data.columns))
    print("\nData Types:\n", data.dtypes)
    print("\nStatistical Summary:\n", data.describe())
    print("\nMissing Values:\n", data.isnull().sum())
    print("\nDuplicate Records:", data.duplicated().sum())

# Compare both datasets to check if their data is identical
print("\n===== DATASET COMPARISON =====")
print("Are CSV and Excel datasets equal?", csv_data.equals(excel_data))
