from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path
from typing import Dict, Iterable, List
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from requests import RequestException


BASE_URL = "https://books.toscrape.com/"
CATALOGUE_URL = urljoin(BASE_URL, "catalogue/")
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_OUTPUT = OUTPUT_DIR / "books_raw.csv"
JSON_OUTPUT = OUTPUT_DIR / "books_raw.json"

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def fetch_soup(session: requests.Session, url: str) -> BeautifulSoup:
    response = session.get(url, timeout=30)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def extract_books_from_listing(session: requests.Session, page_number: int) -> Iterable[Dict[str, object]]:
    if page_number == 1:
        page_url = urljoin(BASE_URL, "catalogue/page-1.html")
    else:
        page_url = urljoin(BASE_URL, f"catalogue/page-{page_number}.html")

    soup = fetch_soup(session, page_url)
    products = soup.select("article.product_pod h3 a")

    for product in products:
        relative_url = product.get("href", "")
        product_url = urljoin(CATALOGUE_URL, relative_url)
        product_soup = fetch_soup(session, product_url)
        yield extract_book_details(product_soup, product_url)


def extract_book_details(product_soup: BeautifulSoup, product_url: str) -> Dict[str, object]:
    title = product_soup.select_one("div.product_main h1").get_text(strip=True)
    price_text = product_soup.select_one("p.price_color").get_text(strip=True)
    availability_text = product_soup.select_one("p.availability").get_text(" ", strip=True)
    breadcrumb_items = product_soup.select("ul.breadcrumb li")
    category = breadcrumb_items[2].get_text(strip=True) if len(breadcrumb_items) > 2 else "Unknown"

    rating_classes = product_soup.select_one("p.star-rating").get("class", [])
    rating_label = next((cls for cls in rating_classes if cls in RATING_MAP), "Unknown")

    return {
        "title": title,
        "category": category,
        "price_gbp": parse_price(price_text),
        "rating": RATING_MAP.get(rating_label, 0),
        "availability": availability_text,
        "product_url": product_url,
    }


def parse_price(price_text: str) -> float:
    cleaned = (
        price_text.replace("£", "")
        .replace("Â", "")
        .replace(",", "")
        .strip()
    )
    return float(cleaned)


def write_csv(rows: List[Dict[str, object]], output_path: Path) -> None:
    if not rows:
        raise ValueError("No rows to write.")

    with output_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(rows: List[Dict[str, object]], output_path: Path) -> None:
    with output_path.open("w", encoding="utf-8") as json_file:
        json.dump(rows, json_file, indent=2, ensure_ascii=False)


def scrape_books(pages: int, pause_seconds: float) -> List[Dict[str, object]]:
    session = requests.Session()
    # Ignore broken proxy variables from the local machine and use a direct connection.
    session.trust_env = False
    session.headers.update(
        {
            "User-Agent": "Mozilla/5.0 (compatible; MiniProjectBigData/1.0)",
        }
    )

    all_books: List[Dict[str, object]] = []

    for page_number in range(1, pages + 1):
        books = list(extract_books_from_listing(session, page_number))
        all_books.extend(books)
        if pause_seconds > 0:
            time.sleep(pause_seconds)

    return all_books


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Scrape books.toscrape.com and save raw data.")
    parser.add_argument("--pages", type=int, default=5, help="Number of catalog pages to scrape.")
    parser.add_argument(
        "--pause",
        type=float,
        default=0.5,
        help="Pause in seconds between listing pages.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    try:
        books = scrape_books(pages=args.pages, pause_seconds=args.pause)
    except RequestException as exc:
        raise SystemExit(
            "Scraping failed. Check your internet access and proxy configuration. "
            f"Original error: {exc}"
        ) from exc

    write_csv(books, CSV_OUTPUT)
    write_json(books, JSON_OUTPUT)

    print(f"Scraped {len(books)} books")
    print(f"CSV file: {CSV_OUTPUT}")
    print(f"JSON file: {JSON_OUTPUT}")


if __name__ == "__main__":
    main()
