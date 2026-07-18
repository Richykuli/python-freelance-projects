"""
Web Scraper — Book Data Extractor
-----------------------------------
Scrapes book titles, prices, and stock availability from
books.toscrape.com (a site built for scraping practice)
and saves the results to a CSV file.

Usage:
    python book_scraper.py
"""

import csv
import requests
from bs4 import BeautifulSoup

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = "books.csv"


def scrape_page(page_number: int) -> list[dict]:
    """Scrape a single page and return a list of book dicts."""
    url = BASE_URL.format(page_number)
    response = requests.get(url)

    if response.status_code != 200:
        return []  # No more pages

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    results = []
    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip()
        availability = book.find("p", class_="instock availability").text.strip()

        results.append({
            "title": title,
            "price": price,
            "availability": availability,
        })

    return results


def scrape_all_pages(max_pages: int = 5) -> list[dict]:
    """Scrape multiple pages and combine the results."""
    all_books = []

    for page in range(1, max_pages + 1):
        print(f"Scraping page {page}...")
        page_books = scrape_page(page)

        if not page_books:
            print("No more pages found. Stopping.")
            break

        all_books.extend(page_books)

    return all_books


def save_to_csv(books: list[dict], filename: str) -> None:
    if not books:
        print("No data to save.")
        return

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["title", "price", "availability"])
        writer.writeheader()
        writer.writerows(books)

    print(f"\nSaved {len(books)} books to '{filename}'.")


if __name__ == "__main__":
    books = scrape_all_pages(max_pages=5)
    save_to_csv(books, OUTPUT_FILE)
