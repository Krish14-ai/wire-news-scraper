"""
News Scraper Dashboard - Flask app.
Displays scraped headlines, lets the user trigger a manual scrape,
and export collected headlines as CSV.
"""

import csv
import io

from flask import Flask, render_template, jsonify, Response

from scraper.database import init_db, get_all_headlines, get_stats, save_headlines
from scraper.scraper import fetch_headlines
from scraper.scheduler import start_scheduler

app = Flask(__name__)

init_db()
start_scheduler()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/headlines")
def api_headlines():
    headlines = get_all_headlines()
    stats = get_stats()
    return jsonify({"headlines": headlines, "stats": stats})


@app.route("/api/scrape-now", methods=["POST"])
def api_scrape_now():
    headlines = fetch_headlines()

    if not headlines:
        return jsonify({
            "error": "No headlines found. The site's HTML structure may have "
                     "changed - check scraper/scraper.py's SELECTOR_CANDIDATES."
        }), 422

    new_count = save_headlines(headlines)
    return jsonify({
        "scraped": len(headlines),
        "new": new_count,
        "stats": get_stats(),
    })


@app.route("/api/export-csv")
def api_export_csv():
    headlines = get_all_headlines(limit=10000)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Headline", "Link", "Scraped At"])

    for item in headlines:
        writer.writerow([item["headline"], item["link"], item["scraped_at"]])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=headlines_export.csv"}
    )


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=False, use_reloader=False)
