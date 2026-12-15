import json
import re

from ml._llm import MODEL, llm_available, require_client
from server.agents.shopping import search_url
from server.agents.search_similar import ask_search_similar_agent


def _extract_json(text: str) -> dict:
    text = (text or "").strip().replace("```json", "").replace("```", "")
    m = re.search(r"\{.*\}", text, re.DOTALL)
    return json.loads(m.group(0)) if m else {}


def identify_product(input_image: str, text_prompt: str) -> dict:
    client = require_client()
    response = client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a product discovery assistant. Given an image (a video frame that may contain an "
                    "inserted product) and a user prompt, identify the product the user wants to buy. "
                    "Return JSON only: {\"product_name\": \"short product name\", "
                    "\"search_query\": \"concise shopping search query, 2-6 words\", "
                    "\"item_description\": \"one sentence describing the product\", \"is_found\": true}"
                ),
            },
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": text_prompt},
                    {"type": "image_url", "image_url": {"url": input_image}},
                ],
            },
        ],
        max_tokens=512,
    )
    return _extract_json(response.choices[0].message.content)


def ask_search_product_agent(input_image: str | None, text_prompt: str, product_hint: str = "") -> dict:
    info: dict = {}
    if input_image and llm_available():
        try:
            info = identify_product(input_image, text_prompt)
        except Exception as e:
            print(f"Product identification failed ({e})")
    query = (info.get("search_query") or info.get("product_name") or product_hint or text_prompt).strip()
    links = ask_search_similar_agent(query, k=3)
    return {
        "is_found": bool(query),
        "product_name": info.get("product_name") or product_hint or query,
        "item_description": info.get("item_description") or query,
        "search_query": query,
        "search_url": search_url(query),
        "shop_links": links,
    }
