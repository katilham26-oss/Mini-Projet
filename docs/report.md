# Report Template

## Project Title

Web data analysis with Web Scraping, HDFS and MapReduce in Python

## 1. Objective

The objective of this project is to build a simple Big Data processing chain that starts with web scraping, continues with distributed storage in HDFS, and ends with distributed analysis using Hadoop Streaming and MapReduce in Python.

## 2. Data Source

The selected source is `https://books.toscrape.com/`, a public website containing repeated and structured information about books.

The extracted attributes are:

- title
- category
- price_gbp
- rating
- availability
- product_url

## 3. Scraping Phase

The scraping phase is implemented with:

- `requests`
- `BeautifulSoup`

The script navigates through several catalog pages, visits each product page, and extracts the required attributes.

Raw outputs:

- `data/raw/books_raw.csv`
- `data/raw/books_raw.json`

## 4. Data Cleaning Phase

The cleaning script:

- removes duplicates
- normalizes text values
- converts price to numeric format
- standardizes availability information
- removes incomplete records

Output:

- `data/clean/books_clean.csv`

## 5. HDFS Storage

The project uses the following HDFS structure:

```text
/mini_project_bigdata/
|-- raw/
`-- clean/
```

The raw files are stored in `/raw` and the cleaned file is stored in `/clean`.

## 6. MapReduce Analyses

Two analyses are implemented.

### Analysis 1: Number of books by category

This analysis counts the number of books in each category.

Expected interpretation:

- identify the most represented categories
- compare the distribution of categories

### Analysis 2: Average price by category

This analysis computes the average price of books for each category.

Expected interpretation:

- identify expensive and low-cost categories
- compare category positioning by average price

## 7. Result Interpretation

After running the jobs, comment on:

- the dominant categories
- the categories with the highest average price
- the overall distribution of the books
- any imbalance in the source data

## 8. Limits

Main limits of this scraping approach:

- the dataset depends on the current state of the website
- some fields may change if the page structure changes
- scraping many pages may be slower than using an official API
- the analysis remains limited to the visible public data

## 9. Possible Improvements

- scrape all available pages instead of a limited sample
- automate the full pipeline with a shell script
- add visualizations from MapReduce outputs
- schedule repeated scraping to observe changes over time
- add more advanced text processing on book titles

## 10. Conclusion

This project demonstrates a complete mini Big Data workflow that combines collection, distributed storage, and distributed processing in a clear and reproducible way.

