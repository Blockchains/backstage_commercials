"""Optional helper that opens a shopping search page in a browser for the user."""
import os

from playwright.sync_api import sync_playwright
from dotenv import load_dotenv

from server.agents.shopping import search_url

load_dotenv()

HEADLESS = os.getenv("BROWSER_HEADLESS", "false").lower() == "true"


def search_and_collect(product_description: str, k: int = 2) -> list[str]:
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=HEADLESS)
    try:
        page = browser.new_page()
        page.goto(search_url(product_description), wait_until="domcontentloaded")
        page.wait_for_timeout(2000)
        return [search_url(product_description)]
    finally:
        browser.close()
        p.stop()
