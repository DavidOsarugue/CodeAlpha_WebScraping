"""
CodeAlpha Data Analytics Internship - Task 2: Exploratory Data Analysis (EDA)
-------------------------------------------------------------------------------
Loads the scraped book dataset and explores its structure, trends,
and possible data quality issues.
"""

import pandas as pd

pd.set_option("display.width", 120)


def load_data(path="../data/books_dataset.csv"):
    return pd.read_csv(path)
def structure_overview(df):
    print("=" * 60)
    print("1. DATA STRUCTURE")
    print("=" * 60)
    print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n")
    print("Data types:")
    print(df.dtypes, "\n")
    print("First 5 rows:")
    print(df.head(), "\n")


def data_quality_check(df):
    print("=" * 60)
    print("2. DATA QUALITY CHECK")
    print("=" * 60)
    print("Missing values per column:")
    print(df.isna().sum(), "\n")

    dupes = df.duplicated(subset=["title"]).sum()
    print(f"Duplicate titles: {dupes}")

    print(f"\nPrice range: £{df['price'].min():.2f} - £{df['price'].max():.2f}")
    print(f"Rating values present: {sorted(df['rating'].unique())}")
    print(f"Stock range: {df['stock_count'].min() if 'stock_count' in df else df['stock'].min()} "
          f"- {df['stock_count'].max() if 'stock_count' in df else df['stock'].max()}\n")


def descriptive_stats(df):
    print("=" * 60)
    print("3. DESCRIPTIVE STATISTICS")
    print("=" * 60)
    print(df[["price", "rating"]].describe(), "\n")


def category_trends(df):
    print("=" * 60)
    print("4. TRENDS BY CATEGORY")
    print("=" * 60)
    cat_summary = (
        df.groupby("category")
        .agg(num_books=("title", "count"), avg_price=("price", "mean"), avg_rating=("rating", "mean"))
        .sort_values("num_books", ascending=False)
    )
    print("Top 10 categories by number of books:")
    print(cat_summary.head(10), "\n")

    print("Top 5 most expensive categories (avg price):")
    print(cat_summary.sort_values("avg_price", ascending=False).head(5), "\n")


def hypothesis_price_vs_rating(df):
    print("=" * 60)
    print("5. HYPOTHESIS TEST: Does price relate to rating?")
    print("=" * 60)
    corr = df["price"].corr(df["rating"])
    print(f"Correlation between price and rating: {corr:.3f}")
    if abs(corr) < 0.1:
        print("-> Essentially no linear relationship. Makes sense: the site's")
        print("   own disclaimer says prices and ratings were randomly assigned.\n")
    else:
        print("-> Some relationship detected - worth visualizing further.\n")


def key_findings(df):
    print("=" * 60)
    print("6. KEY FINDINGS SUMMARY")
    print("=" * 60)
    findings = [
        f"- Dataset covers {df.shape[0]} books across {df['category'].nunique()} categories.",
        f"- Average price is £{df['price'].mean():.2f} (range £{df['price'].min():.2f}-£{df['price'].max():.2f}).",
        f"- Average rating is {df['rating'].mean():.2f} out of 5.",
        f"- Price and rating show ~no correlation ({df['price'].corr(df['rating']):.3f}), "
        f"consistent with the site's randomly-assigned demo data.",
        f"- Most common category in this sample: {df['category'].value_counts().idxmax()}.",
    ]
    for f in findings:
        print(f)


if __name__ == "__main__":
    df = load_data()
    structure_overview(df)
    data_quality_check(df)
    descriptive_stats(df)
    category_trends(df)
    hypothesis_price_vs_rating(df)
    key_findings(df)
