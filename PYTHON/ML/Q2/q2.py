"""ML Question 2: Load and explore .csv and Excel (.xlsx) datasets using pandas."""

from pathlib import Path

import pandas as pd


def explore(df: pd.DataFrame, label: str) -> None:
    """Print key structural and statistical details of a DataFrame."""
    print(f"\n================ {label} ================")
    print("Shape (rows, cols):", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nData Types:\n", df.dtypes, sep="")
    print("\nFirst 5 Rows:\n", df.head(), sep="")
    print("\nLast 5 Rows:\n", df.tail(), sep="")
    print("\nDataset Info:")
    df.info()
    print("\nSummary Statistics:\n", df.describe().round(2), sep="")
    print("\nMissing Values:\n", df.isnull().sum(), sep="")
    print("\nDuplicate Rows:", df.duplicated().sum())
    for col in df.select_dtypes(include=["object", "category", "str"]).columns:
        print(f"\nValue Counts ({col}):\n{df[col].value_counts()}")


base = Path(__file__).resolve().parent
csv_path = base / "iris.csv"
xlsx_path = base / "iris.xlsx"

# Load CSV dataset
df_csv = pd.read_csv(csv_path)

# Create Excel file if needed, then load it
if not xlsx_path.exists():
    df_csv.to_excel(xlsx_path, index=False, sheet_name="Iris")
df_excel = pd.read_excel(xlsx_path, sheet_name="Iris")

explore(df_csv, f"CSV Dataset ({csv_path.name})")
explore(df_excel, f"Excel Dataset ({xlsx_path.name})")
print("\nCSV and Excel DataFrames match exactly:", df_csv.equals(df_excel))
