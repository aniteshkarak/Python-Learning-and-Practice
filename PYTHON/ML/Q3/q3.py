"""ML Question 3: Handle missing data, encode categorical variables, and perform feature scaling."""

import numpy as np
import pandas as pd

# 1. Sample dataset with missing values, categorical columns, and numeric features
df = pd.DataFrame({
    "City": ["Delhi", "Mumbai", np.nan, "Kolkata", "Mumbai", "Delhi"],
    "Age": [25, 32, np.nan, 45, 29, np.nan],
    "Salary": [45000, np.nan, 54000, 72000, 50000, 61000],
    "Purchased": ["No", "Yes", "No", "Yes", "Yes", "No"],
})
print("=== 1. Original Dataset ===\n", df, "\n\nMissing values:\n", df.isna().sum(), sep="")

# 2. Handle missing data (mean for numeric columns, mode for categorical columns)
num_cols = ["Age", "Salary"]
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())
df["City"] = df["City"].fillna(df["City"].mode()[0])
print("\n=== 2. After Handling Missing Data ===\n", df.round(2), "\n\nMissing values:\n", df.isna().sum(), sep="")

# 3. Encode categorical variables (label encoding + one-hot encoding)
df["Purchased"] = df["Purchased"].map({"No": 0, "Yes": 1})
df_encoded = pd.get_dummies(df, columns=["City"], dtype=int)
print("\n=== 3. After Encoding Categorical Variables ===\n", df_encoded.round(2), sep="")

# 4. Perform feature scaling on numeric columns
X = df_encoded[num_cols]
standardized = (X - X.mean()) / X.std(ddof=0)
normalized = (X - X.min()) / (X.max() - X.min())

print("\n=== 4a. Standardization (Z-score: mean=0, std=1) ===\n", standardized.round(3), sep="")
print("\n=== 4b. Min-Max Normalization (range [0, 1]) ===\n", normalized.round(3), sep="")
