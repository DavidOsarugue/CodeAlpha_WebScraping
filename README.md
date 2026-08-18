# CodeAlpha Data Analytics Internship — Books to Scrape Project

Covers all four CodeAlpha Data Analytics tasks in one project, using
[books.toscrape.com](https://books.toscrape.com) — a public sandbox site
built specifically for scraping practice.

## Tasks completed

| Task | Script | What it does |
|---|---|---|
| 1. Web Scraping | `scripts/scraper.py` | Scrapes every book's title, price, category, rating, stock, and description from the live site |
| 2. Exploratory Data Analysis | `scripts/eda.py` | Structure, data-quality checks, descriptive stats, category trends, a hypothesis test |
| 3. Data Visualization | `scripts/visualize.py` | 6 charts saved to `outputs/` (price distribution, ratings, categories, price-vs-rating, dashboard) |
| 4. Sentiment Analysis | `scripts/sentiment.py` | Lexicon-based classifier (Positive/Negative/Neutral) applied to book descriptions |

## Project structure

```
CodeAlpha_BooksDataAnalytics/
├── README.md
├── requirements.txt
├── data/
│   ├── books_raw.csv                  # 128-book sample dataset (price, category, rating, stock)
│   └── book_descriptions_sample.csv   # 5 books with full text descriptions
├── scripts/
│   ├── scraper.py                     # run this locally to scrape all ~1000 books live
│   ├── eda.py
│   ├── visualize.py
│   └── sentiment.py
└── outputs/
    ├── price_distribution.png
    ├── rating_counts.png
    ├── top_categories.png
    ├── price_by_rating.png
    ├── avg_price_by_category.png
    ├── dashboard.png
    └── sentiment_results.csv
```

## How to run

```bash
pip install -r requirements.txt

# Task 1 - scrape the full live catalog (needs internet access)
cd scripts
python scraper.py          # writes data/books_dataset.csv (~1000 books)

# Task 2 - EDA
python eda.py

# Task 3 - charts
python visualize.py

# Task 4 - sentiment analysis
python sentiment.py
```

## Notes on the data

- `books_raw.csv` is a 128-book sample (title, price, category, rating,
  stock) pulled from the site to develop and demo the EDA/visualization
  code without needing a live connection every time.
- `scraper.py` is the full, real scraper — run it on your own machine to
  regenerate the complete ~1000-book dataset (`books_dataset.csv`) with
  descriptions included. Once you have that file, just point `eda.py` /
  `visualize.py` at it instead of `books_raw.csv` for the full-scale version.
- The site's own disclaimer states prices and ratings are randomly
  assigned for demo purposes — that's confirmed in the EDA (price and
  rating show ~no correlation).

## Next steps for internship submission

1. Push this folder to GitHub as `CodeAlpha_BooksDataAnalytics`.
2. Record a short video walking through the code and results.
3. Post on LinkedIn tagging @CodeAlpha with the video + repo link.
4. Submit via the internship submission form.
