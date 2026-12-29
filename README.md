# Autonomous Web Scraper & Data Extractor

A modular Python web scraper that navigates paginated e-commerce listings on [Books to Scrape](https://books.toscrape.com/), parses structured HTML data with BeautifulSoup4, and exports clean CSV and JSON datasets.

## Features
- **Autonomous pagination:** Automatically detects and follows `Next` page links.
- **Resilient fetching:** Uses `requests.Session`, custom `User-Agent` headers, timeouts, and exponential backoff retries for transient HTTP errors.
- **Clean parsing:** Extracts title, numeric price (`GBP`), star rating, stock availability, and absolute product/image URLs.
- **Deduplication & polite scraping:** Prevents duplicate records and adds a short delay between page requests.
- **Dual export:** Saves structured outputs to both CSV and JSON.

## Tech Stack
- Python 3
- `requests`
- `BeautifulSoup4` & `lxml`

## Project Structure
```text
autonomous-web-scraper/
├── data/
│   ├── books_dataset.csv
│   └── books_dataset.json
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── fetcher.py
│   ├── parser.py
│   └── exporter.py
├── main.py
├── requirements.txt
└── README.md