from server.agents.shopping import search_url


def ask_search_similar_agent(product_description: str, k: int = 2) -> list[str]:
    """Generic web shopping search links for similar products."""
    q = (product_description or "").strip()
    variants = [q, f"{q} alternatives", f"best {q}", f"{q} similar", f"cheap {q}"]
    return [search_url(v) for v in variants[: max(1, k)]]
