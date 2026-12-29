import logging
import time
from src.config import CSV_PATH, JSON_PATH, MAX_PAGES, POLITE_DELAY, START_URL
from src.exporter import save_to_csv, save_to_json
from src.fetcher import create_session, fetch_html
from src.parser import parse_books_page

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)


def run_scraper() -> None:
    session = create_session()
    current_url: str | None = START_URL
    all_records: list[dict] = []
    seen_urls: set[str] = set()
    page_count = 0

    while current_url and page_count < MAX_PAGES:
        page_count += 1
        logger.info("Scraping page %d: %s", page_count, current_url)

        html = fetch_html(session, current_url)
        if not html:
            logger.warning("Stopping early due to fetch failure on %s", current_url)
            break

        page_records, next_url = parse_books_page(html, current_url)

        # Deduplicate by product URL
        for record in page_records:
            url = record["product_url"]
            if url not in seen_urls:
                seen_urls.add(url)
                all_records.append(record)

        logger.info("Extracted %d records (Total: %d)", len(page_records), len(all_records))
        current_url = next_url
        if current_url and page_count < MAX_PAGES:
            time.sleep(POLITE_DELAY)

    save_to_csv(all_records, CSV_PATH)
    save_to_json(all_records, JSON_PATH)
    logger.info("Done! Saved %d clean records to %s and %s", len(all_records), CSV_PATH, JSON_PATH)


if __name__ == "__main__":
    run_scraper()