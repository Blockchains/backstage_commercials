import os

from server.agents.amazon import collect_product_links, search_url


def ask_search_similar_agent(product_description: str, k: int = 2) -> list[str]:
    """Real Amazon product links when the search page can be read, else the search URL."""
    links: list[str] = []
    if os.getenv("AMAZON_SCRAPE", "true").lower() == "true":
        try:
            links = collect_product_links(product_description, k=k)
        except Exception as e:
            print(f"Amazon search via Playwright unavailable ({type(e).__name__}: {str(e)[:120]})")
    if not links:
        links = [search_url(product_description)]
    return links
