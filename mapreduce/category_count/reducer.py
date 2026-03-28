from __future__ import annotations

import sys


def emit(category: str | None, count: int) -> None:
    if category is not None:
        print(f"{category}\t{count}")


def main() -> None:
    current_category = None
    current_count = 0

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        category, value = line.split("\t", 1)
        count = int(value)

        if current_category == category:
            current_count += count
        else:
            emit(current_category, current_count)
            current_category = category
            current_count = count

    emit(current_category, current_count)


if __name__ == "__main__":
    main()

