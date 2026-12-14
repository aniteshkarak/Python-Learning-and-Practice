"""ML Question 1: Visualize a dataset using Matplotlib and Seaborn (scatter plots and bar charts)."""

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def load_iris_dataset(data_dir: Path) -> pd.DataFrame:
    """Load the Iris dataset from local CSV if available, otherwise fetch via Seaborn."""
    local_csv = data_dir / "iris.csv"
    if local_csv.exists():
        return pd.read_csv(local_csv)
    df = sns.load_dataset("iris")
    df.to_csv(local_csv, index=False)
    return df


def print_dataset_insights(df: pd.DataFrame) -> None:
    """Print summary statistics and class-level insights to the console."""
    feature_cols = [col for col in df.columns if col != "species"]

    print("=== Iris Dataset Overview ===")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print(f"Missing values:\n{df.isna().sum().to_string()}\n")
    print("Species distribution:")
    print(df["species"].value_counts().to_string(), "\n")
    print("Mean feature measurements by species (cm):")
    print(df.groupby("species")[feature_cols].mean().round(2).to_string(), "\n")


def plot_visualizations(df: pd.DataFrame, output_path: Path) -> None:
    """Create a 2x2 dashboard of scatter plots and bar charts and save to disk."""
    sns.set_theme(style="whitegrid", palette="Set2")
    feature_cols = [col for col in df.columns if col != "species"]

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle(
        "Iris Dataset Exploratory Visualization (Scatter Plots & Bar Charts)",
        fontsize=15,
        fontweight="bold",
        y=0.98,
    )

    # 1. Scatter Plot: Petal Length vs Petal Width (strongest class separation)
    sns.scatterplot(
        data=df,
        x="petal_length",
        y="petal_width",
        hue="species",
        style="species",
        s=75,
        alpha=0.85,
        ax=axes[0, 0],
    )
    axes[0, 0].set_title("Scatter Plot: Petal Length vs. Petal Width")
    axes[0, 0].set_xlabel("Petal Length (cm)")
    axes[0, 0].set_ylabel("Petal Width (cm)")
    axes[0, 0].legend(title="Species")

    # 2. Scatter Plot: Sepal Length vs Sepal Width (shows class overlap)
    sns.scatterplot(
        data=df,
        x="sepal_length",
        y="sepal_width",
        hue="species",
        style="species",
        s=75,
        alpha=0.85,
        ax=axes[0, 1],
    )
    axes[0, 1].set_title("Scatter Plot: Sepal Length vs. Sepal Width")
    axes[0, 1].set_xlabel("Sepal Length (cm)")
    axes[0, 1].set_ylabel("Sepal Width (cm)")
    axes[0, 1].legend(title="Species")

    # 3. Bar Chart: Sample count per species (class balance check)
    species_counts = df["species"].value_counts().reset_index()
    species_counts.columns = ["species", "count"]
    bar_ax = sns.barplot(
        data=species_counts,
        x="species",
        y="count",
        hue="species",
        legend=False,
        ax=axes[1, 0],
    )
    axes[1, 0].set_title("Bar Chart: Sample Count by Species")
    axes[1, 0].set_xlabel("Species")
    axes[1, 0].set_ylabel("Number of Samples")
    axes[1, 0].set_ylim(0, 60)
    for container in bar_ax.containers:
        bar_ax.bar_label(container, padding=3)

    # 4. Grouped Bar Chart: Mean feature values across species
    mean_melted = (
        df.groupby("species")[feature_cols]
        .mean()
        .reset_index()
        .melt(id_vars="species", var_name="feature", value_name="mean_cm")
    )
    mean_melted["feature"] = mean_melted["feature"].str.replace("_", " ").str.title()
    grouped_ax = sns.barplot(
        data=mean_melted,
        x="feature",
        y="mean_cm",
        hue="species",
        ax=axes[1, 1],
    )
    axes[1, 1].set_title("Bar Chart: Average Feature Measurements by Species")
    axes[1, 1].set_xlabel("Feature")
    axes[1, 1].set_ylabel("Mean Value (cm)")
    axes[1, 1].legend(title="Species")
    for container in grouped_ax.containers:
        grouped_ax.bar_label(container, fmt="%.1f", fontsize=8, padding=2)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(output_path, dpi=150)
    print(f"Saved visualization figure to: {output_path}")

    # Skip blocking GUI display when running with a non-interactive backend (e.g. Agg)
    if matplotlib.get_backend().lower() != "agg":
        plt.show()
    plt.close(fig)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    df = load_iris_dataset(base_dir)
    print_dataset_insights(df)
    plot_visualizations(df, base_dir / "iris_visualizations.png")


if __name__ == "__main__":
    main()
