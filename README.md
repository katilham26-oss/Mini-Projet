# Big Data Mini Project

Analyse de donnees web avec Web Scraping, HDFS et MapReduce en Python

## Project Summary

This repository contains a complete mini Big Data pipeline built for the course assignment:

- web data collection with `requests` and `BeautifulSoup`
- raw and cleaned dataset preparation
- distributed storage workflow for `HDFS`
- two `MapReduce` analyses with Hadoop Streaming
- a final report and a short video script for presentation

The public data source used in this project is:

- `https://books.toscrape.com/`

This website is a good educational target because it exposes repeated and structured book data.

## Features

- Multi-page web scraping
- Export of raw data to `CSV` and `JSON`
- Data cleaning and normalization
- HDFS-ready folder organization
- Category counting with MapReduce
- Average price calculation by category
- Local MapReduce simulation for fast verification
- Final report template in French
- Script for a 2-minute presentation video

## Tech Stack

- Python
- requests
- BeautifulSoup
- CSV / JSON
- Hadoop HDFS
- Hadoop Streaming
- MapReduce

## Project Structure

```text
mini projet/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- data/
|   |-- raw/
|   |-- clean/
|   `-- sample/
|-- docs/
|   |-- final_report_fr.md
|   |-- hdfs_commands.md
|   |-- report.md
|   `-- video_script_fr.md
|-- mapreduce/
|   |-- average_price/
|   `-- category_count/
|-- output/
`-- src/
```

## Extracted Fields

The scraper extracts the following information for each book:

- `title`
- `category`
- `price_gbp`
- `rating`
- `availability`
- `product_url`

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Workflow

### 1. Scrape the website

```bash
python src/scraper.py --pages 5
```

Generated files:

- `data/raw/books_raw.csv`
- `data/raw/books_raw.json`

### 2. Clean the collected data

```bash
python src/clean_data.py
```

Generated file:

- `data/clean/books_clean.csv`

### 3. Test the MapReduce logic locally

```bash
python src/run_local_mapreduce.py
```

This script runs both analyses locally on:

- `data/clean/books_clean.csv` if it exists
- otherwise `data/sample/books_clean_sample.csv`

### 4. Upload data to HDFS

All HDFS commands are documented here:

- [hdfs_commands.md](/c:/Users/KATEBI/Desktop/mini%20projet/docs/hdfs_commands.md)

### 5. Run Hadoop Streaming jobs

Two analyses are included:

#### Category count

```bash
hdfs dfs -cat /mini_project_bigdata/clean/books_clean.csv | python mapreduce/category_count/mapper.py | sort | python mapreduce/category_count/reducer.py
```

#### Average price by category

```bash
hdfs dfs -cat /mini_project_bigdata/clean/books_clean.csv | python mapreduce/average_price/mapper.py | sort | python mapreduce/average_price/reducer.py
```

For the complete Hadoop Streaming commands, see:

- [hdfs_commands.md](/c:/Users/KATEBI/Desktop/mini%20projet/docs/hdfs_commands.md)

## Example Local Results

After scraping one page and running the local pipeline, the project produced results such as:

- dominant categories: `Poetry`, `Default`, `Music`, `Young Adult`
- highest average prices: `History`, `Historical Fiction`, `Sequential Art`

These observations can be reused in the oral presentation and final report.

## Deliverables Included

This repository already includes:

- source code for scraping and cleaning
- MapReduce scripts
- HDFS command guide
- report template
- final French report
- 2-minute presentation script

Useful documents:

- [final_report_fr.md](/c:/Users/KATEBI/Desktop/mini%20projet/docs/final_report_fr.md)
- [video_script_fr.md](/c:/Users/KATEBI/Desktop/mini%20projet/docs/video_script_fr.md)

## Submission Checklist

Before submitting, make sure to:

1. run the scraper on your machine
2. generate the cleaned dataset
3. execute the HDFS commands in your Hadoop environment
4. run the two Hadoop Streaming analyses
5. push the repository to GitHub
6. record the short presentation video
7. submit the requested form

## Notes

- The website content may evolve over time, so exact numeric results can change
- Hadoop commands depend on your lab environment and Hadoop installation
- The local verification script is useful when Hadoop is not immediately available

## Author

Mini project prepared for a Big Data course assignment.

