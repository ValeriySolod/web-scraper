from scraper.parser import scrape_books
from scraper.saver import save_to_csv, save_to_json


def main():
    url = "https://books.toscrape.com/"
    books = scrape_books(url)

    save_to_csv(books, "data/books.csv")
    save_to_json(books, "data/books.json")

    print(f"Готово! Зібрано книг: {len(books)}")
    print("Файли збережено у папці data/")


if __name__ == "__main__":
    main()