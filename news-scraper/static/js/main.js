const headlineFeed = document.getElementById("headline-feed");
const tickerTrack = document.getElementById("ticker-track");
const totalCount = document.getElementById("total-count");
const lastScrape = document.getElementById("last-scrape");
const scrapeBtn = document.getElementById("scrape-btn");
const toolbarStatus = document.getElementById("toolbar-status");

async function loadHeadlines() {
    try {
        const res = await fetch("/api/headlines");
        const data = await res.json();
        renderHeadlines(data.headlines);
        renderStats(data.stats);
    } catch (err) {
        toolbarStatus.textContent = "Could not load headlines.";
    }
}

function renderStats(stats) {
    totalCount.textContent = `${stats.total_headlines} headlines tracked`;
    lastScrape.textContent = stats.last_scrape
        ? `Last scrape: ${formatTimestamp(stats.last_scrape)}`
        : "Last scrape: —";
}

function formatTimestamp(isoString) {
    const date = new Date(isoString + "Z");
    return date.toLocaleString(undefined, {
        month: "short", day: "numeric", hour: "2-digit", minute: "2-digit"
    });
}

function renderHeadlines(headlines) {
    if (!headlines.length) {
        headlineFeed.innerHTML = `<p class="empty-text">No headlines yet — click "Scrape Now" or wait for the next scheduled run.</p>`;
        tickerTrack.innerHTML = `<span class="ticker-item">No headlines scraped yet.</span>`;
        return;
    }

    headlineFeed.innerHTML = "";
    headlines.forEach((item, i) => {
        const div = document.createElement("div");
        div.className = "headline-item";
        div.style.animationDelay = `${i * 0.02}s`;
        div.innerHTML = `
            <a href="${item.link}" target="_blank" rel="noopener">${escapeHtml(item.headline)}</a>
            <span class="headline-timestamp">${formatTimestamp(item.scraped_at)}</span>
        `;
        headlineFeed.appendChild(div);
    });

    // Ticker shows the most recent 10 headlines, looping
    const tickerItems = headlines.slice(0, 10)
        .map(h => `<span class="ticker-item">${escapeHtml(h.headline)}</span>`)
        .join("");
    tickerTrack.innerHTML = tickerItems + tickerItems; // duplicate for seamless loop
}

function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

scrapeBtn.addEventListener("click", async () => {
    scrapeBtn.disabled = true;
    toolbarStatus.textContent = "Scraping...";

    try {
        const res = await fetch("/api/scrape-now", { method: "POST" });
        const data = await res.json();

        scrapeBtn.disabled = false;

        if (!res.ok) {
            toolbarStatus.textContent = data.error || "Scrape failed.";
            return;
        }

        toolbarStatus.textContent = `Found ${data.scraped}, ${data.new} new.`;
        loadHeadlines();

    } catch (err) {
        scrapeBtn.disabled = false;
        toolbarStatus.textContent = "Network error.";
    }
});

// Load on page open, and refresh every 60s to reflect scheduled scrapes
loadHeadlines();
setInterval(loadHeadlines, 60000);
