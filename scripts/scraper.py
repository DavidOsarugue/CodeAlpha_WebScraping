"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
------------------------------------------------------------
Scrapes the full book catalog from https://books.toscrape.com/
(a site built specifically for scraping practice) and saves a
clean dataset to data/books_dataset.csv.

For every book, collects:
    title, price, category, rating (1-5), stock_count,
    availability, description, upc

Run this on your own machine (needs an internet connection):
    pip install requests beautifulsoup4 pandas
    python scraper.py

Notes:
- Includes a short delay between requests to be polite to the server.
- Star ratings are stored on the page as a CSS class (e.g. "star-rating Three"),
  so we map the word to a number.
"""

import time
import csv
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/"
CATALOGUE_PAGE = "https://books.toscrape.com/catalogue/page-{}.html"

RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def get_book_links(max_pages=50):
    """Walk every catalogue page and collect each book's detail-page URL."""
    links = []
    for page in range(1, max_pages + 1):
        url = CATALOGUE_PAGE.format(page)
        resp = requests.get(url)
        if resp.status_code != 200:
            break  # ran out of pages

        soup = BeautifulSoup(resp.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")
        if not books:
            break

        for book in books:
            href = book.h3.a["href"]
            # links on later pages are relative differently than page 1;
            # normalizing by stripping any leading "../" segments handles both
            clean_href = href.replace("../../../", "").replace("../../", "")
            links.append(BASE_URL + clean_href)

        print(f"Page {page}: found {len(books)} books")
        time.sleep(0.5)

    return links


def scrape_book(url):
    """Scrape a single book's detail page."""
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "html.parser")

    title = soup.h1.text.strip()

    price_text = soup.find("p", class_="price_color").text.strip()
    price = float(price_text.replace("£", "").replace("Â", ""))

    availability_text = soup.find("p", class_="instock availability").text.strip()

    rating_class = soup.find("p", class_="star-rating")["class"][1]
    rating = RATING_WORDS.get(rating_class, None)

    breadcrumb = soup.find("ul", class_="breadcrumb").find_all("a")
    category = breadcrumb[2].text.strip() if len(breadcrumb) > 2 else "unknown"

    desc_tag = soup.find("div", id="product_description")
    description = desc_tag.find_next_sibling("p").text.strip() if desc_tag else ""

    upc = soup.find("table").find("td").text.strip()

    # pull the number in parentheses out of "In stock (22 available)"
    stock_count = 0
    if "(" in availability_text:
        try:
            stock_count = int(availability_text.split("(")[1].split(" ")[0])
        except (IndexError, ValueError):
            stock_count = 0

    return {
        "title": title,
        "price": price,
        "category": category,
        "rating": rating,
        "stock_count": stock_count,
        "availability": availability_text,
        "description": description,
        "upc": upc,
    }


def main():
    print("Collecting book links from the catalogue...")
    links = get_book_links()
    print(f"Found {len(links)} books total.\n")

    rows = []
    for i, link in enumerate(links, start=1):
        try:
            row = scrape_book(link)
            rows.append(row)
            if i % 50 == 0:
                print(f"Scraped {i}/{len(links)} books...")
        except Exception as e:
            print(f"Skipped {link}: {e}")
        time.sleep(0.2)

    out_path = "../data/books_dataset.csv"
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nDone. Saved {len(rows)} books to {out_path}")


if __name__ == "__main__":
    main()
