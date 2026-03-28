from __future__ import annotations

import subprocess
import sys
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "clean" / "books_clean.csv"
SAMPLE_DATA_FILE = BASE_DIR / "data" / "sample" / "books_clean_sample.csv"


def run_pipeline(mapper: Path, reducer: Path, label: str) -> None:
    source_file = DATA_FILE if DATA_FILE.exists() else SAMPLE_DATA_FILE
    if not source_file.exists():
        raise FileNotFoundError(f"Missing clean file: {DATA_FILE}")

    with source_file.open("r", encoding="utf-8") as input_file:
        mapper_result = subprocess.run(
            [sys.executable, str(mapper)],
            stdin=input_file,
            capture_output=True,
            text=True,
            check=True,
        )

    sorted_mapper_output = "\n".join(sorted(line for line in mapper_result.stdout.splitlines() if line.strip()))

    reducer_result = subprocess.run(
        [sys.executable, str(reducer)],
        input=sorted_mapper_output,
        capture_output=True,
        text=True,
        check=True,
    )

    print(f"\n=== {label} ===")
    print(f"Source: {source_file}")
    print(reducer_result.stdout.strip() or "No output")


def main() -> None:
    run_pipeline(
        BASE_DIR / "mapreduce" / "category_count" / "mapper.py",
        BASE_DIR / "mapreduce" / "category_count" / "reducer.py",
        "Books by category",
    )
    run_pipeline(
        BASE_DIR / "mapreduce" / "average_price" / "mapper.py",
        BASE_DIR / "mapreduce" / "average_price" / "reducer.py",
        "Average price by category",
    )


if __name__ == "__main__":
    main()
