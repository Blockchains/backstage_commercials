"""Amazon helpers that never need a login.

Product discovery returns real Amazon search URLs built from the product
description (the LLM identifies the product; it does not invent product links).
When Playwright + Chromium are installed, the search page is also opened to
collect real product (/dp/) links; if Amazon blocks the automated browser or
Playwright is unavailable, the search URL is returned instead.
"""
import os
import re
from urllib.parse import quote_plus, urlparse

from dotenv import load_dotenv

load_dotenv()

AMAZON_DOMAIN = os.getenv("AMAZON_DOMAIN", "https://www.amazon.com").rstrip("/")


def search_url(query: str) -> str:
    return f"{AMAZON_DOMAIN}/s?k={quote_plus((query or '').strip())}"


def is_amazon_url(url: str) -> bool:
    try:
        host = urlparse(url).hostname or ""
    except Exception:
        return False
    return urlparse(url).scheme in ("http", "https") and bool(re.search(r"(^|\.)amazon\.[a-z.]+$", host))


def collect_product_links(query: str, k: int = 3, timeout_ms: int = 15000) -> list[str]:
    """Open the Amazon search page headlessly and return up to k product links."""
    from playwright.sync_api import sync_playwright

    links: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            page = browser.new_page(user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"))
            page.goto(search_url(query), wait_until="domcontentloaded", timeout=timeout_ms)
            page.wait_for_selector("[data-component-type='s-search-result']", timeout=timeout_ms)
            cards = page.locator("[data-component-type='s-search-result']")
            for i in range(cards.count()):
                card = cards.nth(i)
                asin = card.get_attribute("data-asin") or ""
                if not re.fullmatch(r"[A-Z0-9]{10}", asin):
                    continue
                sponsored = card.locator(".puis-sponsored-label-text, .s-sponsored-label-text").count() > 0
                if sponsored:
                    continue
                links.append(f"{AMAZON_DOMAIN}/dp/{asin}")
                if len(links) >= k:
                    break
        finally:
            browser.close()
    return links
