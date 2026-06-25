# Web Scraper

Програма для автоматичного збору даних із вебсайтів за допомогою Python та бібліотеки BeautifulSoup.

## Можливості

- Збір інформації з вебсторінок.
- Аналіз HTML за допомогою BeautifulSoup.
- Збереження результатів у форматах CSV та JSON.
- Простий графічний інтерфейс (Tkinter).
- Обробка помилок під час підключення до сайту.

---

## Використані технології

- Python 3
- requests
- BeautifulSoup4
- lxml
- Tkinter

---

## Структура проєкту

```text
web-scraper/
│
├── data/
│   ├── books.csv
│   └── books.json
│
├── scraper/
│   ├── __init__.py
│   ├── parser.py
│   └── saver.py
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Встановлення

Створіть віртуальне середовище:

```bash
python -m venv venv
```

Активуйте його.

### Windows (PowerShell)

```powershell
venv\Scripts\Activate.ps1
```

### Windows (Git Bash)

```bash
source venv/Scripts/activate
```

Встановіть залежності:

```bash
pip install -r requirements.txt
```

---

## Запуск програми

### Графічний інтерфейс

```bash
python app.py
```

### Запуск через консоль

```bash
python main.py
```

---

## Результат

Після завершення роботи створюються файли:

- `data/books.csv`
- `data/books.json`

---

## Джерело даних

Для демонстрації використовується сайт:

https://books.toscrape.com/

Цей сайт спеціально створений для навчання вебскрейпінгу.

---

## Автор

Valeriy Solod
