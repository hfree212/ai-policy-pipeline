"""
scraper.py
==========
Scrapes public AI-policy / responsible-AI pages and counts theme-keyword
mentions per page. Respects robots.txt and rate-limits requests.

CLI:
    python -m ai_policy_pipeline.scraper
    python -m ai_policy_pipeline.scraper --sources my_sources.csv --out my_scrape.csv
"""

import csv
import re
import time
import logging
import argparse
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import urlparse
from urllib import robotparser

import requests
from bs4 import BeautifulSoup

from .config import (
    SOURCES, THEMES, USER_AGENT, REQUEST_DELAY_SECONDS, REQUEST_TIMEOUT,
    RAW_SCRAPE_CSV, OUTPUT_DIR,
)

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)


@dataclass
class ScrapedDoc:
    organisation: str
    sector: str
    region: str
    url: str
    status: str = "pending"
    word_count: int = 0
    theme_counts: dict = field(default_factory=dict)


def robots_allowed(url: str, user_agent: str = USER_AGENT) -> bool:
    """Check robots.txt before fetching. Fails open only if robots.txt itself
    can't be reached (common on gov/NGO sites without one)."""
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    rp = robotparser.RobotFileParser()
    try:
        rp.set_url(robots_url)
        rp.read()
        return rp.can_fetch(user_agent, url)
    except Exception:
        return True


def fetch_clean_text(url: str) -> str:
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=REQUEST_TIMEOUT)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "noscript", "svg"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    return re.sub(r"\s+", " ", text).strip()


def count_theme_mentions(text: str) -> dict:
    text_lower = text.lower()
    return {
        theme: sum(len(re.findall(pat, text_lower)) for pat in patterns)
        for theme, patterns in THEMES.items()
    }


def scrape_all(sources=None, delay=REQUEST_DELAY_SECONDS) -> list:
    sources = sources or SOURCES
    results = []
    for org, sector, region, url in sources:
        doc = ScrapedDoc(organisation=org, sector=sector, region=region, url=url)
        log.info(f"Scraping {org} — {url}")
        try:
            if not robots_allowed(url):
                doc.status = "blocked_by_robots"
                log.warning(f"  blocked by robots.txt")
                results.append(doc)
                continue

            text = fetch_clean_text(url)
            doc.word_count = len(text.split())
            doc.theme_counts = count_theme_mentions(text)
            doc.status = "ok"
            log.info(f"  ok — {doc.word_count} words")
        except Exception as e:
            doc.status = f"error: {e}"
            log.error(f"  failed: {e}")
        results.append(doc)
        time.sleep(delay)
    return results


def write_csv(results, path=RAW_SCRAPE_CSV):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    theme_names = list(THEMES.keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["organisation", "sector", "region", "url", "status", "word_count"] + theme_names)
        for doc in results:
            row = [doc.organisation, doc.sector, doc.region, doc.url, doc.status, doc.word_count]
            row += [doc.theme_counts.get(t, "") for t in theme_names]
            writer.writerow(row)
    log.info(f"Wrote {len(results)} rows to {path}")


def load_sources_csv(path):
    sources = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            sources.append(tuple(row[:4]))
    return sources


def main():
    parser = argparse.ArgumentParser(description="Scrape AI policy pages and count theme mentions.")
    parser.add_argument("--sources", help="CSV with organisation,sector,region,url columns")
    parser.add_argument("--out", default=str(RAW_SCRAPE_CSV))
    parser.add_argument("--delay", type=float, default=REQUEST_DELAY_SECONDS)
    args = parser.parse_args()

    src = load_sources_csv(args.sources) if args.sources else SOURCES
    results = scrape_all(src, delay=args.delay)
    write_csv(results, Path(args.out))


if __name__ == "__main__":
    main()
