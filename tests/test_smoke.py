"""Smoke tests that need no API keys, GPU or network."""
import io
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

for k in ("XAI_API_KEY", "GEMINI_API_KEY", "OPENROUTER_API_KEY"):
    os.environ.pop(k, None)


class ImportTests(unittest.TestCase):
    def test_imports_without_keys(self):
        import ml._llm as llm
        import ml.select_frame  # noqa: F401
        import ml.insert_product  # noqa: F401
        import ml.pipeline  # noqa: F401
        import server.app  # noqa: F401
        self.assertIsNone(llm.PROVIDER)


class LlmProviderTests(unittest.TestCase):
    def test_priority(self):
        import importlib
        import ml._llm as llm
        os.environ["OPENROUTER_API_KEY"] = "x"
        self.assertEqual(llm.pick_provider()[0], "openrouter")
        os.environ["XAI_API_KEY"] = "y"
        self.assertEqual(llm.pick_provider()[0], "xai")
        os.environ["LLM_PROVIDER"] = "openrouter"
        self.assertEqual(llm.pick_provider()[0], "openrouter")
        for k in ("OPENROUTER_API_KEY", "XAI_API_KEY", "LLM_PROVIDER"):
            os.environ.pop(k, None)
        importlib.reload(llm)


class BboxTests(unittest.TestCase):
    def test_normalize(self):
        from ml.insert_product import normalize_bbox
        self.assertEqual(normalize_bbox({"x": 0.1, "y": 0.2, "width": 0.3, "height": 0.4}),
                         {"x": 0.1, "y": 0.2, "width": 0.3, "height": 0.4})
        b = normalize_bbox([10, 20, 30, 40])
        self.assertAlmostEqual(b["x"], 0.1)
        b = normalize_bbox({"x1": 100, "y1": 200, "x2": 300, "y2": 500})
        self.assertAlmostEqual(b["width"], 0.2)
        b = normalize_bbox({"x": 0.9, "y": 0.9, "width": 0.5, "height": 0.5})
        self.assertLessEqual(b["x"] + b["width"], 1.0 + 1e-9)


class AmazonTests(unittest.TestCase):
    def test_urls(self):
        from server.agents.amazon import is_amazon_url, search_url
        self.assertEqual(search_url("water bottle"), "https://www.amazon.com/s?k=water+bottle")
        self.assertTrue(is_amazon_url("https://www.amazon.co.uk/dp/B000000000"))
        self.assertFalse(is_amazon_url("https://example.com/?u=amazon.com"))
        self.assertFalse(is_amazon_url("javascript:alert(1)"))

    def test_cart_degrades_to_link(self):
        from server.agents.add_to_cart import ask_add_to_shopping_cart
        r = ask_add_to_shopping_cart("https://www.amazon.com/dp/B000000000")
        self.assertFalse(r["added"])
        self.assertEqual(r["open_url"], "https://www.amazon.com/dp/B000000000")
        r = ask_add_to_shopping_cart("coffee mug")
        self.assertEqual(r["open_url"], "https://www.amazon.com/s?k=coffee+mug")


class ApiTests(unittest.TestCase):
    def setUp(self):
        os.environ["AMAZON_SCRAPE"] = "false"
        from server.app import app
        self.c = app.test_client()

    def test_health_and_errors(self):
        self.assertEqual(self.c.get("/health").status_code, 200)
        self.assertEqual(self.c.get("/render/status/nope").status_code, 404)
        self.assertEqual(self.c.post("/render").status_code, 400)

    def test_similar_returns_search_url(self):
        r = self.c.post("/select-similar-from-amazon", json={"product_description": "desk lamp"})
        self.assertEqual(r.get_json()["amazon_links"], ["https://www.amazon.com/s?k=desk+lamp"])

    def test_find_with_product_name_only(self):
        r = self.c.post("/find-it-on-amazon", json={"product_name": "yoga mat"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json()["search_url"], "https://www.amazon.com/s?k=yoga+mat")

    def test_shot_selection_without_llm(self):
        import tempfile
        import cv2
        import numpy as np
        from ml.select_frame import find_best_product_placement_shot
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "clip.mp4")
            w = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"mp4v"), 25, (320, 180))
            rng = np.random.default_rng(0)
            base = rng.integers(0, 255, (180, 320, 3), dtype=np.uint8)
            for i in range(150):
                frame = base.copy() if i < 75 else 255 - base
                w.write(frame)
            w.release()
            res = find_best_product_placement_shot(video_path=path)
            self.assertIsNotNone(res["best_shot_start_frame"])
            self.assertLess(res["best_shot_start_frame"], res["best_shot_end_frame"])


if __name__ == "__main__":
    unittest.main()
