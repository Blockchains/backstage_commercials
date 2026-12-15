"""Neutral shopping helpers.

Product discovery returns generic web shopping search URLs (Google Shopping) built
from the product description. Links are never invented: only a search URL for the
query, or the advertiser's own product page URL when one was supplied.
"""
import os
from urllib.parse import quote_plus, urlparse

from dotenv import load_dotenv

load_dotenv()

SHOPPING_SEARCH_BASE = os.getenv("SHOPPING_SEARCH_BASE", "https://www.google.com/search?tbm=shop&q=").strip()


def search_url(query: str) -> str:
    return f"{SHOPPING_SEARCH_BASE}{quote_plus((query or '').strip())}"


def is_http_url(url: str) -> bool:
    try:
        parsed = urlparse(url or "")
    except Exception:
        return False
    return parsed.scheme in ("http", "https") and bool(parsed.hostname)
