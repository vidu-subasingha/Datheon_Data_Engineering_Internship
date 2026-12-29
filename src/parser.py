from urllib.parse import urljoin
from bs4 import BeautifulSoup

RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_books_page(html: str, page_url: str) -> tuple[list[dict], str | None]:
    soup = BeautifulSoup(html, "lxml")
    records: list[dict] = []

    for article in soup.select("article.product_pod"):
        title_tag = article.select_one("h3 a")
        price_tag = article.select_one("p.price_color")
        availability_tag = article.select_one("p.instock.availability")
        rating_tag = article.select_one("p.star-rating")
        image_tag = article.select_one("div.image_container img")

        title = title_tag["title"].strip() if title_tag else None
        raw_price = price_tag.get_text(strip=True) if price_tag else ""
        price_gbp = float(raw_price.replace("£", "").strip()) if raw_price else None

        rating_word = rating_tag["class"][1] if rating_tag and len(rating_tag["class"]) > 1 else None
        rating = RATING_MAP.get(rating_word)

        availability = availability_tag.get_text(strip=True) if availability_tag else "Unknown"
        in_stock = "in stock" in availability.lower()

        product_url = urljoin(page_url, title_tag["href"]) if title_tag else None
        image_url = urljoin(page_url, image_tag["src"]) if image_tag else None

        if title and price_gbp is not None:
            records.append(
                {
                    "title": title,
                    "price_gbp": price_gbp,
                    "rating": rating,
                    "in_stock": in_stock,
                    "availability_text": availability,
                    "product_url": product_url,
                    "image_url": image_url,
                }
            )

    # Locate next page link for autonomous pagination
    next_link = soup.select_one("li.next a")
    next_url = urljoin(page_url, next_link["href"]) if next_link else None

    return records, next_url