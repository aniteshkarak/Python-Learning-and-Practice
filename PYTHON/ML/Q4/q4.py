from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pandas.plotting import scatter_matrix

# Load Iris dataset from local CSV (avoids blocked sklearn DLL on Windows)
df = pd.read_csv(Path(__file__).parent / "iris.csv")

# Display dataset
print("First 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# Separate features and target
X = df.iloc[:, :4]
y = df['species']

# Split training and testing data (80% train, 20% test)
idx = np.random.default_rng(42).permutation(len(df))
split = int(0.8 * len(df))
X_train, X_test = X.iloc[idx[:split]], X.iloc[idx[split:]]
y_train, y_test = y.iloc[idx[:split]], y.iloc[idx[split:]]

# Display shapes
print("\nTraining and Testing Shapes:")
print("X_train:", X_train.shape)
print("X_test:", X_test.shape)
print("y_train:", y_train.shape)
print("y_test:", y_test.shape)

# Create Scatter Matrix colored by species
scatter_matrix(
    df.iloc[:, :4],
    c=y.astype("category").cat.codes,
    cmap="viridis",
    s=40,
    alpha=0.8,
    figsize=(10, 8),
    diagonal='hist'
)

plt.suptitle("Iris Dataset Scatter Matrix")
plt.tight_layout()
plt.savefig(Path(__file__).parent / "iris_scatter_matrix.png", dpi=150)
plt.show()
