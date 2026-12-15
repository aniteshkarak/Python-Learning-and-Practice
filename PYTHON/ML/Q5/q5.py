from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset from local CSV (avoids blocked sklearn DLL on Windows)
df = pd.read_csv(Path(__file__).parent / "iris.csv")
X = df[["petal_length", "petal_width"]].to_numpy()

# Run K-Means clustering (k=3, best inertia across 10 random starts)
rng = np.random.default_rng(42)
best_inertia = float("inf")

for _ in range(10):
    centers = X[rng.choice(len(X), 3, replace=False)].copy()
    for _ in range(100):
        dists = np.linalg.norm(X[:, None] - centers, axis=2)
        cur_labels = np.argmin(dists, axis=1)
        new_centers = np.array([X[cur_labels == i].mean(axis=0) for i in range(3)])
        if np.allclose(centers, new_centers):
            break
        centers = new_centers
    inertia = sum(np.sum((X[cur_labels == i] - centers[i]) ** 2) for i in range(3))
    if inertia < best_inertia:
        best_inertia, labels, centroids = inertia, cur_labels, centers

# Display cluster information
print("K-Means Clustering")
print("Total Data:", len(X))
print("\nCluster Counts:")
print(pd.Series(labels).value_counts().sort_index())

print("\nCluster Centroids:")
print(np.round(centroids, 3))

# Visualize clusters and centroids
plt.figure(figsize=(8, 5))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap="viridis", s=50)
plt.scatter(centroids[:, 0], centroids[:, 1], color="red", marker="X", s=200, label="Centroids")

plt.title("K-Means Clustering")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.legend()
plt.tight_layout()
plt.savefig(Path(__file__).parent / "kmeans_clusters.png", dpi=150)
plt.show()
