# Import required libraries
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Iris dataset using Pandas
file_path = Path(__file__).parent / "iris.csv"
iris = pd.read_csv(file_path)

# Calculate average sepal length for each species
avg_sepal = iris.groupby("species")["sepal_length"].mean().reset_index()
print("Average Sepal Length by Species:")
print(avg_sepal)

# Create a figure with 2 side-by-side graphs
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# 1. Scatter plot: Sepal Length vs Petal Length
sns.scatterplot(
    data=iris,
    x="sepal_length",
    y="petal_length",
    hue="species",
    s=70,
    ax=ax1
)
ax1.set_title("Sepal Length vs Petal Length")
ax1.set_xlabel("Sepal Length (cm)")
ax1.set_ylabel("Petal Length (cm)")
ax1.legend(title="Species")

# 2. Bar chart: Average Sepal Length of each species
sns.barplot(
    data=avg_sepal,
    x="species",
    y="sepal_length",
    hue="species",
    dodge=False,
    legend=True,
    ax=ax2
)
ax2.set_title("Average Sepal Length by Species")
ax2.set_xlabel("Flower Species")
ax2.set_ylabel("Average Sepal Length (cm)")
ax2.legend(title="Species")

# Display both graphs clearly
plt.tight_layout()
plt.savefig(Path(__file__).parent / "iris_visualizations.png", dpi=150)
plt.show()
