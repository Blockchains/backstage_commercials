from server.agents.amazon import is_amazon_url, search_url


def ask_add_to_shopping_cart(product_url: str, add_to_wishlist: str = "") -> dict:
    """Adding to a cart or wishlist needs the shopper's own signed-in Amazon session.

    The server never signs in, so it returns the real Amazon link for the user's
    browser to open, where they can add the item themselves.
    """
    url = product_url if is_amazon_url(product_url) else search_url(product_url)
    return {
        "agent_finished": False,
        "added": False,
        "open_url": url,
        "action": "wishlist" if add_to_wishlist else "cart",
        "message": "Open this Amazon page to add the item yourself (the server does not sign in to Amazon).",
    }
