"""
Runs the scraper on a recurring schedule in a background thread,
so the Flask app keeps collecting headlines automatically while running.

Uses the lightweight 'schedule' library instead of Celery - no message
broker (Redis/RabbitMQ) needed, which keeps setup simple for a portfolio
project while still demonstrating scheduled/automated scraping.
"""

import threading
import time
import schedule

from scraper.scraper import fetch_headlines
from scraper.database import save_headlines

SCRAPE_INTERVAL_MINUTES = 30


def run_scrape_job():
    headlines = fetch_headlines()
    if headlines:
        new_count = save_headlines(headlines)
        print(f"[Scheduler] Scraped {len(headlines)} headlines, {new_count} new.")
    else:
        print("[Scheduler] No headlines found - selectors may need updating.")


def _run_scheduler_loop():
    schedule.every(SCRAPE_INTERVAL_MINUTES).minutes.do(run_scrape_job)

    # Run once immediately on startup so there's data right away
    run_scrape_job()

    while True:
        schedule.run_pending()
        time.sleep(5)


def start_scheduler():
    """
    Starts the scheduler loop in a daemon thread so it doesn't block
    the Flask server and shuts down cleanly when the app exits.
    """
    thread = threading.Thread(target=_run_scheduler_loop, daemon=True)
    thread.start()
