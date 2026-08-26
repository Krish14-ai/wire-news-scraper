"""
Scrapes news headlines from a configured URL using BeautifulSoup.

IMPORTANT (read this if scraping stops returning results):
News websites frequently change their HTML structure/class names during
redesigns. If this scraper suddenly returns 0 headlines, the site's HTML
has likely changed. Fix: open the target URL in a browser, right-click a
headline -> "Inspect", find its tag/class, and add that as a new entry
at the top of SELECTOR_CANDIDATES below. This is normal scraper
maintenance, not a bug in this code.
"""

import requests
from bs4 import BeautifulSoup

TARGET_URL = "https://www.thehindu.com/news/national/"

# Tried in order, top to bottom, until one returns results.
# Add new selectors here if the site's layout changes.
SELECTOR_CANDIDATES = [
    "h3.title a",
    "h2.title a",
    ".story-card75x1-text a",
    "a.story-card-33-text",
    ".element h3 a",
    "h3 a",
]

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
    )
}


def fetch_headlines(url: str = TARGET_URL, limit: int = 20) -> list:
    """
    Fetches the page and extracts headline text + link using the first
    selector that returns results. Returns a list of dicts:
    [{"headline": ..., "link": ...}, ...]
    """
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for selector in SELECTOR_CANDIDATES:
        elements = soup.select(selector)
        if elements:
            results = []
            seen = set()

            for el in elements:
                text = el.get_text(strip=True)
                link = el.get("href", "")

                if link and not link.startswith("http"):
                    link = "https://www.thehindu.com" + link

                if text and text not in seen:
                    seen.add(text)
                    results.append({"headline": text, "link": link})

                if len(results) >= limit:
                    break

            if results:
                return results

    # No selector matched - the site's structure has likely changed
    return []
