<div align="center">

# 📰 WIRE — Automated News Headline Tracker

### Set it once. It scrapes forever.

An automated news scraper that pulls fresh headlines on a schedule, stores them
in a searchable database, and gives you a live newsroom-style dashboard — with
zero manual work after setup.

![Python](https://img.shields.io/badge/Python-3.14%20Ready-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-000000?style=for-the-badge&logo=flask&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-Scraping-43B02A?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-07405E?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

</div>

---

## ⚡ Why this project?

Most scraper tutorials stop at "print the data to console." **WIRE** goes further —
it runs **on autopilot**, remembers what it already collected, gives you a real
dashboard to browse everything, and lets you export it all with one click.

No Celery. No Redis. No heavyweight ML dependencies slowing down your setup.
Just clean, dependable automation — built to run on the **latest Python (3.14)**
without a single compatibility headache.

---

## 🖼️ Screenshots

> _Add your own screenshots/GIF here after running the app — this is what makes
> your GitHub repo and LinkedIn post stand out. A screen recording of the
> scrolling ticker + live "Scrape Now" button works great._

<div align="center">

<!-- Replace the lines below with your actual screenshots -->
<!-- ![Dashboard](docs/screenshot-dashboard.png) -->
<!-- ![Ticker in action](docs/screenshot-ticker.gif) -->

**📸 Dashboard preview — _add screenshot here_**

**🎥 Live ticker demo — _add GIF here_**

</div>

---

## ✨ Features

| | |
|---|---|
| 🔁 | **Automated scheduled scraping** — new headlines every 30 minutes, no manual work |
| ⚡ | **Manual "Scrape Now" trigger** — run it on demand straight from the dashboard |
| 🧹 | **Smart deduplication** — the same headline is never stored twice |
| 📤 | **One-click CSV export** — download your entire collected dataset instantly |
| 📡 | **Live scrolling news ticker** — newsroom-style, auto-refreshing UI |
| 🪶 | **Genuinely lightweight** — 4 dependencies, no message broker, no bloat |

---

## 🛠️ Tech Stack

| Layer          | Technology                             |
|----------------|------------------------------------------|
| Backend        | Python, Flask                           |
| Scraping       | `requests`, `BeautifulSoup4`             |
| Scheduling     | `schedule` (lightweight, no broker needed) |
| Database       | SQLite                                  |
| Frontend       | HTML, CSS, JavaScript (vanilla)         |

---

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

---

## 🚀 Getting Started

This project uses only lightweight, pure-Python-friendly packages —
**no TensorFlow, spaCy, or OpenCV** — so it runs on newer Python versions
like **3.14** without needing an older virtual environment.

```bash
# 1. Clone the repo
git clone https://github.com/deepanshu-bisht-dev/wire-news-scraper.git
cd wire-news-scraper

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run it
python app.py
```

Open **`http://localhost:5003`** — it scrapes immediately on startup, then
keeps re-scraping automatically every 30 minutes in the background. 🎉

---

## ⚠️ When scraping suddenly returns nothing

News websites redesign their HTML from time to time — when that happens, the
scraper's selectors stop matching. **This is normal scraper maintenance, not a
bug.** Fix it in under a minute:

1. Open the target URL in your browser
2. Right-click a headline → **Inspect**
3. Note its tag/class name
4. Add it as a new entry at the top of `SELECTOR_CANDIDATES` in `scraper/scraper.py`

The scraper tries each selector in order until one works — so you can keep a
running list of fallbacks as the site evolves.

---

## 🔍 How It Works

```
   requests            BeautifulSoup           SQLite
──────────────►    ──────────────────►    ──────────────►
 fetch raw HTML      extract headlines      dedupe + store
                        + links
```

1. On startup, a background thread scrapes immediately, then repeats every 30 min
2. `requests` downloads the target page's HTML
3. `BeautifulSoup` extracts headline text + links using the first matching selector
4. New headlines are saved to SQLite — duplicates are automatically skipped
5. The dashboard polls the API every 60 seconds and updates the live feed + ticker
6. Hit **Scrape Now** for an on-demand run, or **Export CSV** to download everything

---

## 📈 Roadmap

- [ ] Scrape multiple sources simultaneously
- [ ] Keyword-based alerts (get notified when a tracked term appears)
- [ ] Sentiment tagging on collected headlines

---

<div align="center">

Built with ☕ and way too many `pip install` attempts by
**[Deepanshu Bisht](https://github.com/deepanshu-bisht-dev)**
as part of the Python Developer Internship at Codec Technologies.

⭐ If this helped you, consider starring the repo!

</div>
