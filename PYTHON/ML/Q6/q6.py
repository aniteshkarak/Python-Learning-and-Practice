from collections import Counter
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Given dataset
data = {
    'VAR1': [1.713, 0.180, 0.353, 0.940, 1.486,
             1.266, 1.540, 0.459, 0.773],
    'VAR2': [1.586, 1.786, 1.240, 1.566, 0.759,
             1.106, 0.419, 1.799, 0.186],
    'CLASS': [0, 1, 1, 0, 1, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

# Separate input and class
X = df[['VAR1', 'VAR2']].to_numpy()
y = df['CLASS']

# Apply K-Means with 3 clusters (best of 10 starts, avoids blocked sklearn DLL)
rng = np.random.default_rng(42)
best_inertia = float('inf')

for _ in range(10):
    centers = X[rng.choice(len(X), 3, replace=False)].copy()
    for _ in range(100):
        labels = np.argmin(np.linalg.norm(X[:, None] - centers, axis=2), axis=1)
        new_centers = np.array([X[labels == i].mean(axis=0) if np.any(labels == i) else centers[i] for i in range(3)])
        if np.allclose(centers, new_centers):
            break
        centers = new_centers
    inertia = sum(np.sum((X[labels == i] - centers[i]) ** 2) for i in range(3))
    if inertia < best_inertia:
        best_inertia, df['Cluster'], centroids = inertia, labels, centers

# Find majority class in each cluster
cluster_class = {i: Counter(y[df['Cluster'] == i]).most_common(1)[0][0] for i in range(3)}

# Predict new data
new_data = np.array([0.906, 0.606])
cluster = int(np.argmin(np.linalg.norm(centroids - new_data, axis=1)))
prediction = cluster_class[cluster]

# Display results
print("Original Dataset:")
print(df)

print("\nCluster Centroids:")
print(np.round(centroids, 3))

print("\nNew Data: VAR1=0.906, VAR2=0.606")
print("Assigned Cluster:", cluster)
print("Predicted CLASS:", prediction)

# Plot clusters, centroids, and new data point
plt.figure(figsize=(7.5, 5.5))
plt.scatter(X[:, 0], X[:, 1], c=df['Cluster'], cmap='viridis', s=90, edgecolors='black', label='Data Points')
plt.scatter(centroids[:, 0], centroids[:, 1], color='red', marker='X', s=200, label='Centroids')
plt.scatter(new_data[0], new_data[1], color='orange', marker='*', s=280, edgecolors='black',
            label=f'New Point (0.906, 0.606) -> Class {prediction}')

plt.title("K-Means Clustering (k=3) & Prediction")
plt.xlabel("VAR1")
plt.ylabel("VAR2")
plt.grid(True, alpha=0.3)
plt.legend(loc="center left")
plt.tight_layout()
plt.savefig(Path(__file__).parent / "kmeans_predict.png", dpi=150)
plt.show()
