"""
CodeAlpha Data Analytics Internship - Task 3: Data Visualization
--------------------------------------------------------------------
Builds a set of charts from the scraped book dataset and saves them
to the outputs/ folder as PNG images, plus one combined dashboard.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
OUT_DIR = "../outputs/"


def load_data(path="../data/books_raw.csv"):
    return pd.read_csv(path, sep=";")


def price_distribution(df):
    plt.figure(figsize=(8, 5))
    sns.histplot(df["price"], bins=20, kde=True, color="#4C72B0")
    plt.title("Distribution of Book Prices")
    plt.xlabel("Price (£)")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "price_distribution.png", dpi=150)
    plt.close()


def rating_counts(df):
    plt.figure(figsize=(7, 5))
    order = sorted(df["rating"].unique())
    sns.countplot(x="rating", hue="rating", data=df, order=order, palette="viridis", legend=False)
    plt.title("Number of Books by Star Rating")
    plt.xlabel("Star Rating")
    plt.ylabel("Number of Books")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "rating_counts.png", dpi=150)
    plt.close()


def top_categories(df, n=10):
    top = df["category"].value_counts().head(n)
    plt.figure(figsize=(9, 5))
    sns.barplot(x=top.values, y=top.index, hue=top.index, palette="mako", legend=False)
    plt.title(f"Top {n} Categories by Number of Books")
    plt.xlabel("Number of Books")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "top_categories.png", dpi=150)
    plt.close()


def price_by_rating_box(df):
    plt.figure(figsize=(7, 5))
    sns.boxplot(x="rating", y="price", hue="rating", data=df, palette="crest", legend=False)
    plt.title("Price Spread by Star Rating")
    plt.xlabel("Star Rating")
    plt.ylabel("Price (£)")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "price_by_rating.png", dpi=150)
    plt.close()


def avg_price_by_top_category(df, n=10):
    top_cats = df["category"].value_counts().head(n).index
    subset = df[df["category"].isin(top_cats)]
    avg_price = subset.groupby("category")["price"].mean().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(x=avg_price.values, y=avg_price.index, hue=avg_price.index, palette="flare", legend=False)
    plt.title(f"Average Price by Category (Top {n} Categories)")
    plt.xlabel("Average Price (£)")
    plt.ylabel("Category")
    plt.tight_layout()
    plt.savefig(OUT_DIR + "avg_price_by_category.png", dpi=150)
    plt.close()


def dashboard(df):
    """One combined figure - handy for a portfolio screenshot."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    sns.histplot(df["price"], bins=20, kde=True, color="#4C72B0", ax=axes[0, 0])
    axes[0, 0].set_title("Price Distribution")
    axes[0, 0].set_xlabel("Price (£)")

    order = sorted(df["rating"].unique())
    sns.countplot(x="rating", hue="rating", data=df, order=order, palette="viridis", legend=False, ax=axes[0, 1])
    axes[0, 1].set_title("Books by Star Rating")

    top = df["category"].value_counts().head(8)
    sns.barplot(x=top.values, y=top.index, hue=top.index, palette="mako", legend=False, ax=axes[1, 0])
    axes[1, 0].set_title("Top 8 Categories")

    sns.boxplot(x="rating", y="price", hue="rating", data=df, palette="crest", legend=False, ax=axes[1, 1])
    axes[1, 1].set_title("Price Spread by Rating")

    fig.suptitle("Books to Scrape - Data Overview", fontsize=16, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(OUT_DIR + "dashboard.png", dpi=150)
    plt.close()


if __name__ == "__main__":
    df = load_data()
    price_distribution(df)
    rating_counts(df)
    top_categories(df)
    price_by_rating_box(df)
    avg_price_by_top_category(df)
    dashboard(df)
    print("Saved 6 charts to ../outputs/")
