"""CPU-free product insertion using the xAI image editing API (grok-imagine-image).

Replaces the GPU-only FLUX Kontext step (ml/flux.py): the scene frame with the
product pasted at the chosen bounding box and a thin marker rectangle is sent
together with the product reference image, and the model re-renders the product
naturally (lighting, shadows, perspective). Only the pixels inside the placement
box (plus a small margin for shadows) are copied back, so the rest of the frame
stays identical to the source outside that region and the patch can be
propagated across the shot.
"""
import base64
import io
import os

import cv2
import numpy as np
import requests
from PIL import Image, ImageDraw


API_URL = "https://api.x.ai/v1/images/edits"


def available() -> bool:
    return bool(os.getenv("XAI_API_KEY")) and os.getenv("PLACEMENT_BACKEND", "auto").lower() != "paste"


def _data_url(img: Image.Image) -> str:
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def _aspect(w, h) -> str:
    ratios = {"1:1": 1, "16:9": 16 / 9, "9:16": 9 / 16, "4:3": 4 / 3, "3:4": 3 / 4,
              "3:2": 3 / 2, "2:3": 2 / 3, "2:1": 2, "1:2": 0.5}
    r = w / h
    return min(ratios, key=lambda k: abs(np.log(ratios[k] / r)))


def blend_product(scene_path, product_path, bbox, product_description, output_path, timeout=240):
    """bbox: dict x1,y1,x2,y2 in pixels of the scene. Returns output_path."""
    key = os.getenv("XAI_API_KEY")
    if not key:
        raise RuntimeError("XAI_API_KEY not set")
    scene = Image.open(scene_path).convert("RGB")
    product = Image.open(product_path).convert("RGBA")
    W, H = scene.size
    x1, y1 = max(0, int(bbox["x1"])), max(0, int(bbox["y1"]))
    x2, y2 = min(W, int(bbox["x2"])), min(H, int(bbox["y2"]))
    if x2 <= x1 or y2 <= y1:
        raise ValueError(f"invalid bbox {bbox}")

    marked = scene.copy()
    prod = product.resize((x2 - x1, y2 - y1), Image.Resampling.LANCZOS)
    marked.paste(prod, (x1, y1), prod)
    ImageDraw.Draw(marked).rectangle([x1, y1, x2 - 1, y2 - 1], outline=(255, 0, 255), width=3)

    ref = Image.new("RGBA", product.size, (255, 255, 255, 255))
    ref.alpha_composite(product)

    prompt = (
        f"The first image is a video frame. A {product_description} has been roughly pasted inside the magenta "
        f"rectangle. The second image is the reference photo of that {product_description}. "
        f"Re-render the {product_description} inside the rectangle so it looks like a real object in the scene: "
        "match the reference product's shape, colours, label and proportions, match the scene's lighting, "
        "perspective and colour tone, add a natural contact shadow on the surface it stands on, and remove the "
        "magenta rectangle completely. Keep the product entirely inside the rectangle area. Do not change "
        "anything else in the frame: same camera angle, same crop, same background, no new objects or text."
    )
    body = {
        "model": os.getenv("XAI_IMAGE_MODEL", "grok-imagine-image"),
        "prompt": prompt,
        "images": [
            {"type": "image_url", "url": _data_url(marked)},
            {"type": "image_url", "url": _data_url(ref.convert("RGB"))},
        ],
        "aspect_ratio": _aspect(W, H),
        "response_format": "b64_json",
    }
    r = requests.post(API_URL, json=body, headers={"Authorization": f"Bearer {key}"}, timeout=timeout)
    if r.status_code != 200:
        raise RuntimeError(f"xAI image edit failed: HTTP {r.status_code} {r.text[:300]}")
    item = r.json()["data"][0]
    if item.get("b64_json"):
        raw = base64.b64decode(item["b64_json"])
    else:
        raw = requests.get(item["url"], timeout=120).content
    gen = Image.open(io.BytesIO(raw)).convert("RGB")
    gen.save(os.path.splitext(output_path)[0] + "_raw.png")
    if gen.size != (W, H):
        gen = gen.resize((W, H), Image.Resampling.LANCZOS)

    m = max(4, int(0.08 * max(x2 - x1, y2 - y1)))
    rx1, ry1, rx2, ry2 = max(0, x1 - m), max(0, y1 - m), min(W, x2 + m), min(H, y2 + m)
    mask = np.zeros((H, W), np.float32)
    mask[ry1:ry2, rx1:rx2] = 1.0
    k = max(3, (m // 2) * 2 + 1)
    mask = cv2.GaussianBlur(mask, (k, k), 0)[..., None]
    # Validate: the edit must add the product inside the box and leave the rest of the frame alone.
    scene_np = np.array(scene, np.int16)
    gen_np = np.array(gen, np.int16)
    pasted = scene.convert("RGBA")
    pasted.paste(prod, (x1, y1), prod)
    pasted_np = np.array(pasted.convert("RGB"), np.int16)
    inside = np.zeros((H, W), bool)
    inside[ry1:ry2, rx1:rx2] = True
    diff_scene = np.abs(gen_np - scene_np).sum(2) > 40
    product_px = np.abs(pasted_np - scene_np).sum(2) > 30
    outside_frac = float((diff_scene & ~inside).sum() / max(1, (~inside).sum()))
    covered = float((diff_scene & product_px).sum() / max(1, product_px.sum()))
    stats = {"outside_change": round(outside_frac, 3), "product_area_changed": round(covered, 3)}
    print("xAI edit validation:", stats)
    if outside_frac > 0.04 or covered < 0.35:
        raise RuntimeError(f"xAI edit rejected (reframed scene or product missing in box): {stats}")

    out = np.array(scene, np.float32) * (1 - mask) + np.array(gen, np.float32) * mask
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(output_path)
    return output_path
