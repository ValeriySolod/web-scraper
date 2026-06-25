import tkinter as tk
from tkinter import messagebox
from scraper.parser import scrape_books
from scraper.saver import save_to_csv, save_to_json


def run_scraper():
    url = url_entry.get().strip()

    if not url:
        messagebox.showwarning("Помилка", "Введіть URL сайту")
        return

    status_label.config(text="Збір даних... Зачекайте")
    root.update()

    try:
        books = scrape_books(url)

        save_to_csv(books, "data/books.csv")
        save_to_json(books, "data/books.json")

        status_label.config(text=f"Готово! Зібрано книг: {len(books)}")
        messagebox.showinfo(
            "Успіх",
            "Дані успішно збережено у папці data:\n\nbooks.csv\nbooks.json"
        )

    except Exception as error:
        status_label.config(text="Сталася помилка")
        messagebox.showerror("Помилка", str(error))


root = tk.Tk()
root.title("Web Scraper")
root.geometry("500x260")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Web Scraper",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=15)

description_label = tk.Label(
    root,
    text="Введіть URL сайту для збору даних",
    font=("Arial", 11)
)
description_label.pack()

url_entry = tk.Entry(root, width=55, font=("Arial", 11))
url_entry.pack(pady=15)
url_entry.insert(0, "https://books.toscrape.com/")

start_button = tk.Button(
    root,
    text="Запустити скрейпер",
    font=("Arial", 12),
    command=run_scraper
)
start_button.pack(pady=10)

status_label = tk.Label(
    root,
    text="Очікування запуску",
    font=("Arial", 10)
)
status_label.pack(pady=10)

root.mainloop()