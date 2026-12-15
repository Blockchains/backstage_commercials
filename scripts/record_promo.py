"""Record the real Billboard Slots UI doing a full run, with Playwright video recording.

Writes the raw recording and a timeline of step markers (seconds from video start)
to demo-output/promo-raw/. Build the captioned promo with scripts/build_promo.sh.
"""
import json
import shutil
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "demo-output" / "promo-raw"
BASE = "http://localhost:4173/backstage_commercials/?nopromo=1"  # static preview; hide the header video so the promo does not film itself


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir(parents=True)
    marks = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1280, "height": 720},
                                  record_video_dir=str(OUT), record_video_size={"width": 1280, "height": 720})
        page = ctx.new_page()
        t0 = time.time()
        mark = lambda name: marks.append({"step": name, "t": round(time.time() - t0, 2)})

        page.goto(BASE)
        page.wait_for_timeout(1500)
        mark("landing")
        page.wait_for_timeout(2000)

        mark("upload_start")
        inputs = page.locator("input[type=file]")
        inputs.nth(0).set_input_files(str(ROOT / "demo-output" / "sample_clip.mp4"))
        page.wait_for_timeout(1500)
        inputs.nth(1).set_input_files(str(ROOT / "demo-output" / "product_bottle.png"))
        page.wait_for_timeout(1000)
        page.get_by_placeholder("e.g. Wooden Coffee Table").press_sequentially("Aqua Spring water bottle", delay=60)
        page.get_by_placeholder("e.g. $249.99").press_sequentially("$12.99", delay=60)
        page.get_by_test_id("product-url").press_sequentially("https://example.com/shop/aqua-spring", delay=30)
        page.wait_for_timeout(800)
        mark("upload_done")
        page.get_by_role("button", name="Render Product into Video").click()
        mark("processing_start")
        page.wait_for_selector("[data-testid=result]", timeout=400000)
        mark("result_ready")
        page.wait_for_timeout(1000)

        video = page.locator(".video-wrap video")
        video.evaluate("v => { v.muted = true; v.currentTime = 0; return v.play(); }")
        mark("playback_start")
        page.wait_for_timeout(11000)
        video.evaluate("v => v.pause()")
        mark("playback_end")

        details = page.locator(".pipeline-details")
        details.scroll_into_view_if_needed()
        mark("scene_selection")
        page.wait_for_timeout(4000)
        page.locator(".pd-frames").scroll_into_view_if_needed()
        mark("placement")
        page.wait_for_timeout(4500)

        page.locator(".find-row").scroll_into_view_if_needed()
        mark("find_start")
        page.get_by_role("button", name="Find this object").click()
        page.wait_for_selector(".shop-links li", timeout=90000)
        page.locator(".shop-links").first.scroll_into_view_if_needed()
        mark("find_done")
        page.wait_for_timeout(3500)

        page.get_by_role("button", name="Similar products").click()
        page.wait_for_selector("[data-testid=similar-links]", timeout=90000)
        page.locator("[data-testid=similar-links]").scroll_into_view_if_needed()
        mark("similar_done")
        page.wait_for_timeout(4000)
        mark("end")

        vid = page.video
        ctx.close()
        path = vid.path()
        browser.close()
    shutil.move(path, OUT / "raw.webm")
    (OUT / "marks.json").write_text(json.dumps(marks, indent=2))
    print(json.dumps(marks))


if __name__ == "__main__":
    main()
