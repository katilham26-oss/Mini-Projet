from __future__ import annotations

import csv
import sys


def main() -> None:
    reader = csv.DictReader(sys.stdin)
    for row in reader:
        category = row.get("category", "").strip()
        price = row.get("price_gbp", "").strip()

        if not category or not price:
            continue

        try:
            price_value = float(price)
        except ValueError:
            continue

        print(f"{category}\t{price_value}")


if __name__ == "__main__":
    main()

