from server.agents.shopping import is_http_url, search_url


def ask_add_to_shopping_cart(product_url: str, add_to_wishlist: str = "") -> dict:
    """Returns a page for the shopper to open in their own browser.

    If the advertiser supplied a product page URL it is returned as-is; otherwise a
    generic shopping search URL for the product text is returned.
    """
    url = product_url if is_http_url(product_url) else search_url(product_url)
    return {
        "agent_finished": False,
        "added": False,
        "open_url": url,
        "action": "wishlist" if add_to_wishlist else "cart",
        "message": "Open this page to shop for the item.",
    }
