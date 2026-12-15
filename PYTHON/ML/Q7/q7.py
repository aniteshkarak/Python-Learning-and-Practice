
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from pathlib import Path

# Load Iris dataset from current file folder
df = pd.read_csv(Path(__file__).parent / "iris.csv")

# Separate features and target
X = df.iloc[:, :4].values
y = df["species"].values

# Split dataset (80% training, 20% testing)
idx = np.random.default_rng(42).permutation(len(df))
X_train, X_test = X[idx[:120]], X[idx[120:]]
y_train, y_test = y[idx[:120]], y[idx[120:]]

# KNN algorithm (K = 3)
dist = np.linalg.norm(X_test[:, None] - X_train, axis=2)
neighbors = np.argsort(dist, axis=1)[:, :3]

y_pred = np.array([
    Counter(y_train[n]).most_common(1)[0][0]
    for n in neighbors
])

# Calculate accuracy
accuracy = np.mean(y_pred == y_test) * 100

# Confusion matrix
names = sorted(df["species"].unique())
cm = pd.crosstab(
    pd.Series(y_test, name="Actual"),
    pd.Series(y_pred, name="Predicted")
).reindex(index=names, columns=names, fill_value=0)

# Display output
print("===== KNN CLASSIFICATION =====")
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)
print(f"\nAccuracy: {accuracy:.2f}%")

print("\nConfusion Matrix:")
print(cm)

# Display graph
plt.figure(figsize=(7, 5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
plt.title("KNN Confusion Matrix")
plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.tight_layout()

# Save and display graph
plt.savefig(Path(__file__).parent / "knn_graph.png")
plt.show()
