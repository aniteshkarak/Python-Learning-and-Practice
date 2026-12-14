"""ML Question 1: Visualize the Iris dataset with scatter plots and bar charts."""

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

base = Path(__file__).resolve().parent
csv_path = base / "iris.csv"
df = pd.read_csv(csv_path) if csv_path.exists() else sns.load_dataset("iris")
if not csv_path.exists():
    df.to_csv(csv_path, index=False)

features = [c for c in df.columns if c != "species"]
print(f"=== Iris Dataset Overview ===\nShape: {df.shape[0]} rows x {df.shape[1]} columns")
print(f"Missing values:\n{df.isna().sum().to_string()}\n")
print(f"Species distribution:\n{df['species'].value_counts().to_string()}\n")
print(f"Mean feature measurements by species (cm):\n{df.groupby('species')[features].mean().round(2).to_string()}\n")

sns.set_theme(style="whitegrid", palette="Set2")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Iris Dataset Exploratory Visualization (Scatter Plots & Bar Charts)", fontsize=15, fontweight="bold", y=0.98)

for ax, (x, y, title) in zip(axes[0], [
    ("petal_length", "petal_width", "Scatter Plot: Petal Length vs. Petal Width"),
    ("sepal_length", "sepal_width", "Scatter Plot: Sepal Length vs. Sepal Width"),
]):
    sns.scatterplot(data=df, x=x, y=y, hue="species", style="species", s=75, alpha=0.85, ax=ax)
    ax.set(title=title, xlabel=f"{x.replace('_', ' ').title()} (cm)", ylabel=f"{y.replace('_', ' ').title()} (cm)")
    ax.legend(title="Species")

counts = df["species"].value_counts().reset_index(name="count")
b1 = sns.barplot(data=counts, x="species", y="count", hue="species", legend=False, ax=axes[1, 0])
axes[1, 0].set(title="Bar Chart: Sample Count by Species", xlabel="Species", ylabel="Number of Samples", ylim=(0, 60))
for c in b1.containers:
    b1.bar_label(c, padding=3)

means = df.groupby("species")[features].mean().reset_index().melt("species", var_name="feature", value_name="mean_cm")
means["feature"] = means["feature"].str.replace("_", " ").str.title()
b2 = sns.barplot(data=means, x="feature", y="mean_cm", hue="species", ax=axes[1, 1])
axes[1, 1].set(title="Bar Chart: Average Feature Measurements by Species", xlabel="Feature", ylabel="Mean Value (cm)")
axes[1, 1].legend(title="Species")
for c in b2.containers:
    b2.bar_label(c, fmt="%.1f", fontsize=8, padding=2)

plt.tight_layout(rect=[0, 0, 1, 0.95])
out = base / "iris_visualizations.png"
fig.savefig(out, dpi=150)
print(f"Saved visualization figure to: {out}")
if matplotlib.get_backend().lower() != "agg":
    plt.show()
plt.close(fig)
