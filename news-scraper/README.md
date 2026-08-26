# 📰 WIRE — Automated News Headline Tracker

An automated web scraper that periodically collects news headlines, stores
them in a searchable database, and displays them on a live dashboard with
CSV export. Built as part of my Python Developer Internship at
**Codec Technologies**.

## 🚀 Features

- **Automated scheduled scraping** — collects new headlines every 30 minutes
  in the background, no manual work needed
- **Manual "Scrape Now" trigger** — run a scrape on demand from the dashboard
- **Deduplication** — the same headline is never stored twice
- **CSV export** — download all collected headlines with one click
- **Live scrolling news ticker** + clean newsroom-style dashboard
- **Lightweight by design** — no message broker, no heavy ML dependencies;
  built entirely with `requests`, `BeautifulSoup`, and the `schedule` library

## 🛠️ Tech Stack

| Layer          | Technology                          |
|----------------|----------------------------------------|
| Backend        | Python, Flask                        |
| Scraping       | requests, BeautifulSoup4              |
| Scheduling     | `schedule` (lightweight, no broker needed) |
| Database       | SQLite                               |
| Frontend       | HTML, CSS, JavaScript (vanilla)      |

## 📂 Project Structure

```
news-scraper/
├── app.py                    # Flask app & API routes
├── scraper/
│   ├── scraper.py             # Scraping logic (BeautifulSoup)
│   ├── database.py            # SQLite storage
│   └── scheduler.py           # Background scheduled scraping
├── templates/index.html       # Dashboard UI
├── static/css/style.css       # Newsroom-style theming
├── static/js/main.js          # Headline feed, ticker, scrape trigger
├── requirements.txt
└── README.md
```

## ⚙️ Running Locally

This project uses only lightweight, pure-Python-friendly packages
(no TensorFlow, spaCy, or OpenCV), so it works with newer Python
versions like **3.14** without needing an older virtual environment.

```bash
# Clone the repo
git clone https://github.com/deepanshu-bisht-dev/news-scraper.git
cd news-scraper

# Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Visit `http://localhost:5003` in your browser. On first run, it scrapes
immediately, then automatically re-scrapes every 30 minutes in the background.

## ⚠️ If scraping stops returning headlines

News websites change their HTML/CSS structure during redesigns — when that
happens, the scraper's selectors stop matching and it returns zero results.
This is normal scraper maintenance, not a bug:

1. Open the target URL in your browser
2. Right-click a headline → "Inspect"
3. Note its tag and class name
4. Add that as a new entry at the top of `SELECTOR_CANDIDATES` in
   `scraper/scraper.py`

The scraper tries each selector in order until one works, so you can keep
a list of fallbacks as the site evolves.

## 📌 How It Works

1. On startup, a background thread begins running the scraper on a schedule
2. `requests` fetches the target page's HTML
3. `BeautifulSoup` parses it and extracts headline text + links using the
   first matching CSS selector from a configurable fallback list
4. New headlines are saved to SQLite (duplicates are automatically skipped)
5. The dashboard polls `/api/headlines` every 60 seconds to stay up to date
6. Users can trigger an immediate scrape or export all data as CSV

## 📈 Future Improvements

- Support scraping multiple sources at once
- Keyword-based alerts (e.g., notify when a headline contains a tracked term)
- Sentiment tagging on collected headlines

---

Built by [Deepanshu Bisht](https://github.com/deepanshu-bisht-dev) as part of the Python Developer Internship at Codec Technologies.
