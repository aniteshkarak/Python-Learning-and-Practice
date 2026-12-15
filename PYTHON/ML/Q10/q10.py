
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load Iris dataset
df = pd.read_csv(Path(__file__).parent / "iris.csv")

X = df.iloc[:, :4].values
y = df["species"].values

# Standardize data
X = (X - X.mean(axis=0)) / X.std(axis=0)

# Apply PCA
cov = np.cov(X.T)
values, vectors = np.linalg.eigh(cov)

# Select 2 principal components
components = vectors[:, np.argsort(values)[-2:][::-1]]
X_pca = X @ components

# Display output
print("Original Data Shape:", df.iloc[:, :4].shape)
print("Reduced Data Shape:", X_pca.shape)
print("\nFirst 5 PCA Rows:")
print(np.round(X_pca[:5], 2))

# Plot 2D data
plt.figure(figsize=(8, 5))

for species in np.unique(y):
    plt.scatter(
        X_pca[y == species, 0],
        X_pca[y == species, 1],
        label=species
    )

plt.title("Iris Dataset - PCA 2D Visualization")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.legend()
plt.grid()
plt.tight_layout()

plt.savefig(Path(__file__).parent / "pca_graph.png")
plt.show()
