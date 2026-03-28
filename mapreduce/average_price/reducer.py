from __future__ import annotations

import sys


def emit(category: str | None, total: float, count: int) -> None:
    if category is not None and count > 0:
        average = total / count
        print(f"{category}\t{average:.2f}")


def main() -> None:
    current_category = None
    total_price = 0.0
    count = 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        category, value = line.split("\t", 1)

        try:
            price = float(value)
        except ValueError:
            continue

        if current_category == category:
            total_price += price
            count += 1
        else:
            emit(current_category, total_price, count)
            current_category = category
            total_price = price
            count = 1

    emit(current_category, total_price, count)


if __name__ == "__main__":
    main()
