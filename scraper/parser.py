import requests
from bs4 import BeautifulSoup


def scrape_books(url: str) -> list[dict]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "lxml")

    books = []

    book_cards = soup.select(".product_pod")

    for card in book_cards:
        title = card.select_one("h3 a")["title"]
        price = card.select_one(".price_color").text.strip()
        availability = card.select_one(".availability").text.strip()
        rating = card.select_one("p.star-rating")["class"][1]

        books.append(
            {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
            }
        )

    return books