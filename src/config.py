from pathlib import Path

BASE_URL = "https://books.toscrape.com/"
START_URL = "https://books.toscrape.com/catalogue/page-1.html"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

REQUEST_TIMEOUT = 10          # seconds
MAX_RETRIES = 3
BACKOFF_FACTOR = 1.5          # exponential wait between retries
POLITE_DELAY = 0.5            # seconds between page requests
MAX_PAGES = 10                # 20 books/page -> ~200 records (exceeds 100+ requirement)

OUTPUT_DIR = Path("data")
CSV_PATH = OUTPUT_DIR / "books_dataset.csv"
JSON_PATH = OUTPUT_DIR / "books_dataset.json"