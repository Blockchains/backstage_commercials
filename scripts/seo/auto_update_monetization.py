#!/usr/bin/env python3
"""Automated Billboard Slots monetization & growth maintenance.

Run by .github/workflows/monetize-auto-update.yml (daily, on demand, and on relevant pushes).
  1. Rebuilds /pricing/, /book/ and /list-your-slot/ from scripts/seo/build_monetization.py and
     re-applies the shared UX shell (nav, footer, conversion strips) to every static page.
  2. Syncs sitemap.xml: adds /pricing/, /book/, /list-your-slot/ and /win-a-slot/ if missing, drops
     entries whose file no longer exists, and sets each lastmod to the date the page last changed.
  3. Refreshes the monetization section of llms.txt and llms-full.txt.
  4. Runs a quality & brand-compliance audit and exits non-zero on failure.
  5. Optionally pings IndexNow (--indexnow).
Idempotent: a second run makes no further changes.
"""
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "client" / "public"
SITE = "https://billboardslots.com"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
INDEXNOW_FILE = PUB / "d1ba4b3f1a385808edb308400ea567ab.txt"  # public IndexNow key file, served at the site root
INDEXNOW_KEY = INDEXNOW_FILE.read_text(encoding="utf-8").strip() or INDEXNOW_FILE.stem
MONETIZATION = ["/pricing/", "/book/", "/list-your-slot/", "/win-a-slot/"]
TODAY = dt.date.today().isoformat()

NEW_FILES = [
    "client/public/pricing/index.html", "client/public/book/index.html", "client/public/list-your-slot/index.html",
    "client/public/win-a-slot/index.html", "client/public/assets/monetization-config.js", "client/public/assets/monetization.js",
    "client/public/assets/monetization.css", "client/public/assets/billboard-arcade.js", "client/public/assets/billboard-arcade.css",
    "client/public/data/billboard-slots.json", "client/src/App.jsx",
]
FORBIDDEN = [r"\bFBA\b", r"FBA\.ai", r"Film Background Adplacements", r"\bAmazon\b", r"\bGitHub\b",
             r"rendered in[- ]browser", r"in-browser", r"never leaves your (browser|device)"]


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False).stdout.strip()
    except OSError:
        return ""


def url_file(url):
    path = url.replace(SITE, "", 1).split("#")[0].split("?")[0]
    if path in ("", "/"):
        return ROOT / "client" / "index.html"
    rel = path.lstrip("/")
    for cand in (PUB / rel, PUB / rel / "index.html"):
        if cand.is_file():
            return cand
    return None


def last_changed(f):
    rel = f.relative_to(ROOT).as_posix()
    if git("status", "--porcelain", "--", rel):
        return TODAY
    d = git("log", "-1", "--format=%cs", "--", rel)
    return d or TODAY


def sitemap():
    sm_path = PUB / "sitemap.xml"
    text = sm_path.read_text(encoding="utf-8")
    first = text.index("<url>")
    head = text[: text.rfind("\n", 0, first) + 1]
    entries = re.findall(r"[ \t]*<url>.*?</url>[ \t]*\n?", text[len(head):], re.S)
    seen, out, removed = set(), [], []
    for block in entries:
        loc = re.search(r"<loc>(.*?)</loc>", block).group(1).strip()
        if loc in seen:
            continue
        seen.add(loc)
        f = url_file(loc)
        if f is None:
            removed.append(loc)
            continue
        out.append((loc, block, f))
    for p in MONETIZATION:
        u = SITE + p
        if u not in seen and url_file(u):
            out.append((u, None, url_file(u)))
            seen.add(u)
    blocks = []
    for loc, block, f in out:
        lm = last_changed(f)
        if block is None:
            blocks.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{lm}</lastmod>\n  </url>\n")
            continue
        if "<lastmod>" in block:
            old = re.search(r"<lastmod>(.*?)</lastmod>", block).group(1).strip()
            # only move lastmod forward, never backwards
            if lm > old:
                block = re.sub(r"<lastmod>.*?</lastmod>", f"<lastmod>{lm}</lastmod>", block)
        else:
            block = block.replace("</loc>", f"</loc>\n    <lastmod>{lm}</lastmod>", 1)
        if not block.endswith("\n"):
            block += "\n"
        blocks.append(block)
    new = head + "".join(blocks) + "</urlset>\n"
    if new != text:
        sm_path.write_text(new, encoding="utf-8")
    if removed:
        print("sitemap removed missing:", removed)
    return len(blocks)


LLMS_ITEMS = [
    ("/pricing/", "Pricing", "Transparent pricing for creators (free listings, 15% marketplace fee only when a slot is booked), brands (campaign briefs with a 15% platform fee) and agencies (multi-brand partner desk)."),
    ("/book/", "Book creator slots: campaign brief builder", "Brands and agencies configure goal, niche, creator count, budget and launch window, see creator payout, platform fee and total, then send or download the brief."),
    ("/list-your-slot/", "List your slot: creator listing builder", "Creators list a background slot for free, get a suggested rate range from average views and build a shareable listing card."),
    ("/win-a-slot/", "Spin to Win a Billboard Slot", "Free unlimited 3-reel promotional spin game with a streaming digital billboard of 100 brands; jackpot winners can claim a free slot on the wall."),
]
SECTIONS = {
    "llms.txt": ("## Pricing, booking and creator listings", "\n## Blog\n", "\n".join(
        f"- [{n}]({SITE}{p}): {d}" for p, n, d in LLMS_ITEMS)),
    "llms-full.txt": ("## Pricing, booking, creator listings and spin game", "\n## Cities covered", "\n".join(
        f"- {n}: {SITE}{p} — {d}" for p, n, d in LLMS_ITEMS)),
}


def llms():
    """Replace the monetization section (idempotent, also removes accidental duplicates)."""
    for name, (heading, anchor, body) in SECTIONS.items():
        f = PUB / name
        txt = f.read_text(encoding="utf-8")
        pattern = re.compile(r"\n*" + re.escape(heading) + r"\n.*?(?=\n## |\Z)", re.S)
        base = pattern.sub("", txt)
        block = "\n\n" + heading + "\n\n" + body + "\n"
        if anchor in base:
            i = base.index(anchor)
            txt2 = base[:i].rstrip("\n") + block + base[i:]
        else:
            txt2 = base.rstrip("\n") + block
        if not txt2.endswith("\n"):
            txt2 += "\n"
        if txt2 != txt:
            f.write_text(txt2, encoding="utf-8")


def audit():
    errors = []
    sm = (PUB / "sitemap.xml").read_text(encoding="utf-8")
    try:
        ET.fromstring(sm)
    except ET.ParseError as e:
        errors.append(f"sitemap.xml parse error: {e}")
    urls = re.findall(r"<loc>(.*?)</loc>", sm)
    for u in urls:
        if url_file(u) is None:
            errors.append(f"sitemap URL missing on disk: {u}")
    for p in MONETIZATION:
        if SITE + p not in urls:
            errors.append(f"sitemap missing {p}")
        for name in ("llms.txt", "llms-full.txt"):
            if SITE + p not in (PUB / name).read_text(encoding="utf-8"):
                errors.append(f"{name} missing {p}")
        f = url_file(SITE + p)
        if f:
            s = f.read_text(encoding="utf-8")
            if f'<link rel="canonical" href="{SITE}{p}"' not in s:
                errors.append(f"{p} missing self-canonical")
            for m in re.finditer(r'<script type="application/ld\+json">(.*?)<\/script>', s, re.S):
                try:
                    json.loads(m.group(1))
                except json.JSONDecodeError as e:
                    errors.append(f"{p} JSON-LD invalid: {e}")
            if 'class="header ux-header"' not in s or 'href="/pricing/"' not in s:
                errors.append(f"{p} missing shared header/nav")
            for inp in re.findall(r"<input\b[^>]*>", s):
                if re.search(r'type="(number|url)"', inp):
                    if "placeholder=" not in inp or re.search(r'\svalue=', inp):
                        errors.append(f"{p} numeric/url input lacks empty placeholder: {inp[:80]}")
    for name, (heading, _, _) in SECTIONS.items():
        c = (PUB / name).read_text(encoding="utf-8").count(heading)
        if c != 1:
            errors.append(f"{name} has {c} copies of '{heading}'")
    # config valid JS
    cfg = PUB / "assets" / "monetization-config.js"
    r = subprocess.run(["node", "-e", "const fs=require('fs'),vm=require('vm');const ctx={window:{}};vm.createContext(ctx);vm.runInContext(fs.readFileSync(process.argv[1],'utf8'),ctx);const c=ctx.window.BS_MONETIZATION;if(!c||!c.contactEmail||typeof c.marketplaceFeePct!=='number'||!c.stripeLinks||typeof c.webhookUrl!=='string')process.exit(2);console.log('config ok')", str(cfg)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        errors.append("monetization-config.js invalid: " + (r.stderr.strip()[:200]))
    # billboard slots data
    try:
        data = json.loads((PUB / "data" / "billboard-slots.json").read_text(encoding="utf-8"))
        slots = data.get("slots", [])
        if len(slots) != 100:
            errors.append(f"billboard-slots.json should list exactly 100 brands, found {len(slots)}")
        ids = set()
        for s in slots:
            if not str(s.get("url", "")).startswith("https://"):
                errors.append(f"slot {s.get('id')} URL is not https")
            for k in ("id", "brand", "tagline", "category", "accent"):
                if not s.get(k):
                    errors.append(f"slot {s.get('id')} missing {k}")
            blob = json.dumps(s).lower()
            if "amazon" in blob or "github" in blob or "twitch" in blob:
                errors.append(f"slot {s.get('id')} contains a forbidden brand term")
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", str(s.get("accent", ""))):
                errors.append(f"slot {s.get('id')} accent is not a hex colour")
            if s.get("id") in ids:
                errors.append(f"duplicate slot id {s.get('id')}")
            ids.add(s.get("id"))
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"billboard-slots.json invalid: {e}")
    # v8 billboard video rotation: 3 real short product-placement videos with posters
    try:
        vdata = json.loads((PUB / "data" / "billboard-slots.json").read_text(encoding="utf-8"))
        vids = vdata.get("videoRotation", [])
        expected = [("earthset-nikon", "Nikon", "https://www.nikon.com/"), ("avatar-artemis", "OMEGA", "https://www.omegawatches.com/"), ("earthshine-apple", "Apple", "https://www.apple.com/iphone/"), ("cosmic-dawn-trailer", "Nikon", "https://www.nikon.com/"), ("chick-hatching", "GoPro", "https://gopro.com/"),
                    ("icebucket-adidas", "adidas", "https://www.adidas.com/"), ("kinetic-sand", "Apple", "https://www.apple.com/iphone/"),
                    ("artemis-testing-reel", "adidas", "https://www.adidas.com/")]
        if [(v.get("id"), v.get("brand"), v.get("url")) for v in vids] != expected:
            errors.append("billboard-slots.json videoRotation should list the eight full-portrait videos with sound in order")
        for v in vids:
            if v.get("kind") != "video" or not v.get("tagline"):
                errors.append(f"video slot {v.get('id')} missing kind=video or tagline")
            for key, ext in (("video", ".mp4"), ("poster", ".jpg")):
                rel = str(v.get(key, "")).split("?", 1)[0]
                f = PUB / rel.lstrip("/")
                if not rel.startswith("/assets/ads/") or not rel.endswith(ext) or not f.exists():
                    errors.append(f"video slot {v.get('id')} {key} missing: {rel}")
                elif key == "video" and f.stat().st_size > 15_000_000:
                    errors.append(f"video slot {v.get('id')} video is too large ({f.stat().st_size} bytes)")
        js = (PUB / "assets" / "billboard-arcade.js").read_text(encoding="utf-8")
        for needle in ("videoRotation", "bsa-video", "playsinline", "bsa-brand-pill", "var ROTATE_MS = 6000;"):
            if needle not in js:
                errors.append(f"billboard-arcade.js missing video rotation marker {needle!r}")
        css = (PUB / "assets" / "billboard-arcade.css").read_text(encoding="utf-8")
        for needle in (".bsa-video", "object-fit: cover", ".bsa-brand-pill"):
            if needle not in css:
                errors.append(f"billboard-arcade.css missing video rotation marker {needle!r}")
    except (OSError, json.JSONDecodeError) as e:
        errors.append(f"billboard video rotation invalid: {e}")
    # brand compliance on new/monetization files
    for rel in NEW_FILES:
        f = ROOT / rel
        if not f.exists():
            errors.append(f"missing {rel}")
            continue
        s = f.read_text(encoding="utf-8")
        for pat in FORBIDDEN:
            if re.search(pat, s, re.I if "browser" in pat else 0):
                errors.append(f"forbidden term {pat!r} in {rel}")
        if "ismail.malik" in s.lower():
            errors.append(f"personal email exposed in {rel}")
    # shared shell across static pages
    missing_nav = 0
    for f in PUB.rglob("index.html"):
        s = f.read_text(encoding="utf-8")
        if 'class="header ux-header"' in s and 'href="/win-a-slot/"' not in s:
            missing_nav += 1
    home = (ROOT / "client" / "index.html").read_text(encoding="utf-8")
    app = (ROOT / "client" / "src" / "App.jsx").read_text(encoding="utf-8")
    if 'id="bs-arcade"' not in app or "visit-counter" not in app:
        errors.append("homepage missing arcade section or visitor counter")
    if missing_nav:
        errors.append(f"{missing_nav} shared-layout pages missing Win a Slot nav link")
    return errors, len(urls)


def indexnow(urls):
    payload = {"host": "billboardslots.com", "key": INDEXNOW_KEY,
               "keyLocation": f"{SITE}/{INDEXNOW_KEY}.txt", "urlList": urls}
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            code = resp.status
    except urllib.error.HTTPError as e:
        code = e.code
    print(f"IndexNow status {code} for {len(urls)} URLs")
    return code in (200, 202)


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_monetization
    build_monetization.build()
    import build_ux
    build_ux.main()
    n = sitemap()
    llms()
    errors, n2 = audit()
    print(f"sitemap urls: {n}")
    if errors:
        print("AUDIT FAILED")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("audit passed")
    if "--indexnow" in sys.argv:
        urls = re.findall(r"<loc>(.*?)</loc>", (PUB / "sitemap.xml").read_text(encoding="utf-8"))
        if not indexnow(urls):
            sys.exit(1)


if __name__ == "__main__":
    main()
