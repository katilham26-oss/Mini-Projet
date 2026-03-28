from __future__ import annotations

import csv
import sys


def main() -> None:
    reader = csv.DictReader(sys.stdin)
    for row in reader:
        category = row.get("category", "").strip()
        if category:
            print(f"{category}\t1")


if __name__ == "__main__":
    main()

