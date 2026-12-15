from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load Iris dataset and split into training (80%) and testing (20%) sets
df = pd.read_csv(Path(__file__).parent / "iris.csv")
classes = sorted(df["species"].unique())
features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
X = df[features].to_numpy()
y = df["species"].map({name: i for i, name in enumerate(classes)}).to_numpy()

idx = np.random.default_rng(42).permutation(len(df))
X_train, X_test = X[idx[:120]], X[idx[120:]]
y_train, y_test = y[idx[:120]], y[idx[120:]]


# Helper: Gini impurity and best split search (replaces blocked sklearn DecisionTreeClassifier)
def gini(labels):
    counts = np.bincount(labels, minlength=len(classes))
    return 1.0 - float(np.sum((counts / len(labels)) ** 2)), counts.tolist()


def build_tree(X_data, y_data, depth=0, max_depth=3):
    g, counts = gini(y_data)
    node = {"gini": g, "samples": len(y_data), "counts": counts, "class": classes[int(np.argmax(counts))]}
    if depth >= max_depth or g == 0.0 or len(y_data) < 2:
        return node

    best_gini, best_feat, best_thr = g, None, None
    for f in range(X_data.shape[1]):
        vals = np.unique(X_data[:, f])
        for thr in (vals[:-1] + vals[1:]) / 2:
            left = X_data[:, f] <= thr
            if left.any() and not left.all():
                wg = (left.sum() * gini(y_data[left])[0] + (~left).sum() * gini(y_data[~left])[0]) / len(y_data)
                if wg < best_gini:
                    best_gini, best_feat, best_thr = wg, f, float(thr)

    if best_feat is None:
        return node
    mask = X_data[:, best_feat] <= best_thr
    node.update({
        "feat": features[best_feat], "thr": best_thr,
        "left": build_tree(X_data[mask], y_data[mask], depth + 1, max_depth),
        "right": build_tree(X_data[~mask], y_data[~mask], depth + 1, max_depth),
    })
    return node


def predict_one(node, row):
    if "feat" not in node:
        return node["class"]
    branch = "left" if row[features.index(node["feat"])] <= node["thr"] else "right"
    return predict_one(node[branch], row)


# Train Decision Tree and evaluate on test set
tree = build_tree(X_train, y_train, max_depth=3)
y_pred = np.array([predict_one(tree, row) for row in X_test])
y_true = np.array([classes[i] for i in y_test])
accuracy = np.mean(y_pred == y_true) * 100

print("Decision Tree Classification")
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)
print("Accuracy:", round(accuracy, 2), "%")


# Draw the learned Decision Tree and print its split rules
def draw_tree(node, ax, x=0.5, y=0.88, dx=0.23, indent=""):
    colors = {"setosa": "#fc8d62", "versicolor": "#66c2a5", "virginica": "#8da0cb"}
    label = f"{node['feat']} <= {node['thr']:.2f}\n" if "feat" in node else ""
    label += f"gini = {node['gini']:.2f}\nsamples = {node['samples']}\nclass = {node['class']}"
    ax.text(x, y, label, ha="center", va="center", fontsize=8.5,
            bbox=dict(boxstyle="round,pad=0.4", fc=colors[node["class"]], alpha=0.85, ec="black"))

    if "feat" not in node:
        print(f"{indent}|--- class: {node['class']} (samples={node['samples']}, gini={node['gini']:.2f})")
        return

    print(f"{indent}|--- {node['feat']} <= {node['thr']:.2f} (gini={node['gini']:.2f}, samples={node['samples']})")
    for child, side, text in [(node["left"], -1, "True"), (node["right"], 1, "False")]:
        cx, cy = x + side * dx, y - 0.25
        ax.annotate("", xy=(cx, cy + 0.06), xytext=(x, y - 0.06), arrowprops=dict(arrowstyle="->"))
        ax.text((x + cx) / 2, (y + cy) / 2, text, fontsize=8, ha="center", bbox=dict(fc="white", ec="none", pad=1))
        if side == 1:
            print(f"{indent}|--- {node['feat']} >  {node['thr']:.2f}")
        draw_tree(child, ax, cx, cy, dx * 0.55, indent + "|   ")


print("\nDecision Tree Split Rules:")
fig, ax = plt.subplots(figsize=(12, 7))
draw_tree(tree, ax)
ax.set(xlim=(0, 1), ylim=(0, 1), title="Decision Tree Classifier on Iris Dataset")
ax.axis("off")
plt.tight_layout()
plt.savefig(Path(__file__).parent / "decision_tree.png", dpi=150)
plt.show()
