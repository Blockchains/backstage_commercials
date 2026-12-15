"""Quick manual check of the configured vision LLM provider (xAI by default)."""
import sys

from ml._llm import MODEL, pick_provider, require_client


def main(image_url: str) -> None:
    print("provider:", pick_provider(), "model:", MODEL)
    client = require_client()
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": "Describe this image in one sentence."},
            {"type": "image_url", "image_url": {"url": image_url}},
        ]}],
        max_tokens=200,
    )
    print(resp.choices[0].message.content)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png")
