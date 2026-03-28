from __future__ import annotations

import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = BASE_DIR / "data" / "raw" / "books_raw.csv"
CLEAN_DIR = BASE_DIR / "data" / "clean"
CLEAN_FILE = CLEAN_DIR / "books_clean.csv"


def normalize_text(value: str) -> str:
    return " ".join(value.split()).strip()


def normalize_availability(value: str) -> str:
    text = normalize_text(value).lower()
    if "in stock" in text:
        return "In stock"
    if "out of stock" in text:
        return "Out of stock"
    return value


def clean_rows(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    seen_urls: set[str] = set()
    cleaned: list[dict[str, str]] = []

    for row in rows:
        product_url = normalize_text(row.get("product_url", ""))
        title = normalize_text(row.get("title", ""))
        category = normalize_text(row.get("category", ""))

        if not product_url or not title or not category:
            continue

        if product_url in seen_urls:
            continue

        seen_urls.add(product_url)

        cleaned_row = {
            "title": title,
            "category": category,
            "price_gbp": f"{float(row.get('price_gbp', 0) or 0):.2f}",
            "rating": str(int(float(row.get("rating", 0) or 0))),
            "availability": normalize_availability(row.get("availability", "")),
            "product_url": product_url,
        }
        cleaned.append(cleaned_row)

    return cleaned


def main() -> None:
    if not RAW_FILE.exists():
        raise FileNotFoundError(f"Missing raw file: {RAW_FILE}")

    with RAW_FILE.open("r", newline="", encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    cleaned_rows = clean_rows(rows)

    with CLEAN_FILE.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=["title", "category", "price_gbp", "rating", "availability", "product_url"],
        )
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"Cleaned rows: {len(cleaned_rows)}")
    print(f"Output file: {CLEAN_FILE}")


if __name__ == "__main__":
    main()

