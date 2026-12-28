#!/usr/bin/env python3
"""Build the static Billboard Slots blog: /blog/ index and /blog/<slug>/ post pages.

Reads Markdown sources from scripts/blog/posts/*.md (front matter + body), in-article
visual specs from scripts/blog/visuals.py and hero illustrations from
client/public/blog/img/<slug>/ (made by gen_heroes.py), and writes static HTML into
client/public/blog/, which Vite copies into the build unchanged.
Also regenerates client/public/sitemap.xml.
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parent))
from visuals import VIS  # noqa: E402
from post_extras import POST_EXTRAS, LANDING  # noqa: E402
from gen_heroes import PLAN  # noqa: E402
from diagrams import render_diagram  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "scripts" / "blog" / "posts"
OUT = ROOT / "client" / "public" / "blog"
BASE = "/"
SITE = "https://billboardslots.com"
OG_IMAGE = "https://billboardslots.com/og-image.png"
DATE = "2026-12-15"
DATE_HUMAN = "15 December 2026"
MONTHS = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

def post_date(p):
    d = p.get("date") or DATE
    try:
        y, m, day = d.split("-")
        return d, f"{int(day)} {MONTHS[int(m)]} {y}"
    except Exception:
        return DATE, DATE_HUMAN
e = html.escape

MOTIF = {
    "phone": "a smartphone playing a video with a product in the scene", "tv": "a TV screen showing a scene with a product on a surface",
    "billboard": "a billboard showing a product scene", "chart": "a rising bar chart", "funnel": "a layered funnel", "donut": "a ring chart",
    "cards": "creator profile cards", "shield": "a shield with a tick", "doc": "a signed document", "steps": "a path of connected steps",
    "film": "a film strip of scenes", "clapper": "a film clapperboard", "scales": "balance scales", "controller": "a game controller",
    "bag": "a shopping bag holding a can and a bottle", "tag": "a price tag", "coins": "stacks of coins", "globe": "a globe",
    "magnifier": "a magnifying glass", "viewfinder": "a TV scene framed by camera viewfinder corners", "phones3": "three phones playing videos",
    "calendar": "a calendar", "network": "a network of connected touchpoints", "heart": "a heart", "book": "an open book",
}


def hero_alt(n):
    parts = [MOTIF[m] for m in PLAN[n] if m in MOTIF]
    s = parts[0] + (", with " + " and ".join(parts[1:]) if len(parts) > 1 else "")
    return f"Illustration of {s}, on a purple stage with pink, lime and orange accents"


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    meta["body"] = m.group(2).strip()
    meta["related"] = [s.strip() for s in meta.get("related", "").split(",") if s.strip()]
    meta["n"] = int(path.stem)
    return meta


def plain(md):
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    return re.sub(r"[*_\x60]", "", t)


def plain_words(md):
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    t = re.sub(r"[#*|\x60>-]", " ", t)
    return len(t.split())


def sources(md):
    seen = []
    for label, url in re.findall(r"\[([^\]]+)\]\(<?(https?://(?:[^()\s>]|\([^()\s]*\))+)>?\)", md):
        if url not in [u for _, u in seen]:
            seen.append((label, url))
    return seen


def img_paths(slug):
    b = f"{BASE}blog/img/{slug}/"
    return b + "hero-800.webp", b + "hero-1600.webp", f"{SITE}/blog/img/{slug}/og.jpg"


# ---------------------------------------------------------------- visuals
GRAD = [("#8e2fe3", "#f02b9e"), ("#f02b9e", "#ffa62b"), ("#6d1fc0", "#8e2fe3"), ("#8e2fe3", "#c9f23a")]
FGRAD = [("#8e2fe3", "#f02b9e"), ("#c41f86", "#f02b9e"), ("#6d1fc0", "#8e2fe3"), ("#a02bd8", "#d42596")]
SOLID = ["#8e2fe3", "#f02b9e", "#e08600", "#5f8f00"]
CHECK_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M12 2l2.6 6.3L21 9l-5 4.4L17.5 20 12 16.6 6.5 20 8 13.4 3 9l6.4-.7z" fill="currentColor"/></svg>'


def validate(p, spec):
    """Every number in the spec must occur in the post text; quotes must be verbatim."""
    text = plain(p["body"])
    norm = text.replace(",", "")
    blob = json.dumps(spec, ensure_ascii=False)
    blob = re.sub(r'"(after|type|unit|src|diagram_id)": "[^"]*"', "", blob)
    for num in re.findall(r"\d+(?:\.\d+)?", blob):
        words = {"29": "twenty-nine"}
        if num not in norm and words.get(num, "@@") not in norm.lower():
            raise SystemExit(f"{p['slug']}: number {num} in visuals not found in post")
    q = spec.get("quote")
    if q and q not in " ".join(text.split()):
        raise SystemExit(f"{p['slug']}: quote not verbatim")


def find_src(srcs, key):
    for label, url in srcs:
        if key.lower() in (label + url).lower():
            return label, url
    raise SystemExit(f"source {key} not linked in post")


def src_line(srcs, key, prefix="Source"):
    label, url = find_src(srcs, key)
    return f'{prefix}: <a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'


def takeaways_html(items):
    lis = "".join(f"<li>{e(t)}</li>" for t in items)
    return (f'<aside class="takeaways reveal" aria-label="Key takeaways"><div class="tk-h">{CHECK_ICON}Key takeaways</div>'
            f"<ul>{lis}</ul></aside>\n")


def ring(pct, i):
    c = 2 * 3.14159 * 26
    col = SOLID[i % 4]
    return (f'<svg class="ring" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true">'
            f'<circle cx="32" cy="32" r="26" fill="none" stroke="#f1e8f7" stroke-width="8"/>'
            f'<circle class="ring-v" cx="32" cy="32" r="26" fill="none" stroke="{col}" stroke-width="8" stroke-linecap="round" '
            f'stroke-dasharray="{c*pct/100:.1f} {c:.1f}" transform="rotate(-90 32 32)"/></svg>')


def stats_html(stats, srcs):
    out = '<div class="stats reveal">'
    for i, (v, label, key) in enumerate(stats):
        m = re.fullmatch(r"(\d+(?:\.\d+)?)%", v)
        lab, url = find_src(srcs, key)
        out += (f'<figure class="stat">{ring(float(m.group(1)), i) if m else ""}<div class="stat-v">{e(v)}</div>'
                f'<div class="stat-l">{e(label)}</div><figcaption class="stat-s"><a href="{e(url)}" target="_blank" '
                f'rel="noopener noreferrer">{e(lab)}</a></figcaption></figure>')
    return out + "</div>\n"


def viz_html(v, srcs):
    t = v["type"]
    kicker = {"bars": "Chart", "steps": "Process", "cards": "At a glance", "compare": "Comparison",
              "timeline": "Timeline", "funnel": "Framework", "diagram": "Diagram"}[t]
    inner = ""
    if t == "diagram":
        inner = f'<div class="viz-diagram">{render_diagram(v["diagram_id"])}</div>'
    elif t == "bars":
        mx = max(x[1] for x in v["items"])
        for i, (label, val, disp) in enumerate(v["items"]):
            c1, c2 = GRAD[i % 4]
            inner += (f'<div class="bar-row"><div class="bar-top"><span>{e(label)}</span><b>{e(disp)}</b></div>'
                      f'<div class="bar-track"><div class="bar-fill" style="width:{val/mx*100:.1f}%;--c1:{c1};--c2:{c2}"></div></div></div>')
    elif t == "steps":
        inner = '<ol class="steps">' + "".join(
            f'<li style="--c:{SOLID[i%4]};--i:{i}"><span class="n">{i+1}</span><strong>{e(a)}</strong><span class="d">{e(b)}</span></li>'
            for i, (a, b) in enumerate(v["items"])) + "</ol>"
    elif t == "cards":
        inner = '<div class="vcards">' + "".join(
            f'<div class="vcard" style="--c:{SOLID[i%4]};--i:{i}"><span class="k">{i+1:02d}</span><strong>{e(a)}</strong><p>{e(b)}</p></div>'
            for i, (a, b) in enumerate(v["items"])) + "</div>"
    elif t == "compare":
        inner = '<div class="compare">' + "".join(
            f'<div class="cmp-col" style="--c:{SOLID[i%4]};--i:{i}"><div class="cmp-h">{e(name)}</div><ul>'
            + "".join(f"<li>{e(r)}</li>" for r in rows) + "</ul></div>" for i, (name, rows) in enumerate(v["cols"])) + "</div>"
    elif t == "timeline":
        inner = '<ol class="tl">' + "".join(
            f'<li style="--c:{SOLID[i%4]};--i:{i}"><span class="yr">{e(y)}</span><span class="tx">{e(x)}</span></li>'
            for i, (y, x) in enumerate(v["items"])) + "</ol>"
    elif t == "funnel":
        n = len(v["items"])
        inner = '<ol class="fn">' + "".join(
            f'<li style="width:{100 - i*(40/(n-1)):.1f}%;--c1:{FGRAD[i%4][0]};--c2:{FGRAD[i%4][1]};--i:{i}"><strong>{e(a)}</strong><span>{e(b)}</span></li>'
            for i, (a, b) in enumerate(v["items"])) + "</ol>"
    cap = src_line(srcs, v["src"]) if v.get("src") else "Diagram: Billboard Slots, based on this article"
    return (f'<figure class="viz viz-{t} reveal"><div class="viz-k">{kicker}</div><div class="viz-title">{e(v["title"])}</div>'
            f'{inner}<figcaption>{cap}</figcaption></figure>\n')


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", html.unescape(re.sub(r"<[^>]+>", "", s)).lower()).strip("-") or "section"


def enrich(body_html, p, srcs):
    """Add ids to h2s, then insert takeaways, stats, quote and diagrams. Returns (html, toc, counts)."""
    used, toc = set(), []

    def addid(m):
        txt = m.group(2)
        sid = slugify(txt)
        base, k = sid, 2
        while sid in used:
            sid, k = f"{base}-{k}", k + 1
        used.add(sid)
        if m.group(1) == "2":
            toc.append((sid, html.unescape(re.sub(r"<[^>]+>", "", txt))))
        return f'<h{m.group(1)} id="{sid}">{txt}</h{m.group(1)}>'

    body_html = re.sub(r"<h([23])>(.*?)</h\1>", addid, body_html)
    spec = VIS.get(p["n"], {})
    validate(p, spec)
    heads = [(m.start(), int(m.group(1)), html.unescape(re.sub(r"<[^>]+>", "", m.group(2))))
             for m in re.finditer(r'<h([23]) id="[^"]+">(.*?)</h\1>', body_html)]
    inserts = []  # (pos, order, html)
    counts = {"takeaways": 0, "stats": 0, "quote": 0}

    def section_end(idx):
        lvl = heads[idx][1]
        for pos, l2, _ in heads[idx + 1:]:
            if l2 <= lvl:
                return pos
        return len(body_html)

    def after(name):
        for i, (_, _, t) in enumerate(heads):
            if t.strip() == name:
                return section_end(i)
        raise SystemExit(f"{p['slug']}: heading '{name}' not found")

    if spec.get("takeaways"):
        first_p = body_html.find("</p>") + 4
        inserts.append((first_p, 0, takeaways_html(spec["takeaways"])))
        counts["takeaways"] = 1
    h2s = [i for i, h in enumerate(heads) if h[1] == 2]
    if spec.get("stats"):
        inserts.append((section_end(h2s[0]), 1, stats_html(spec["stats"], srcs)))
        counts["stats"] = len(spec["stats"])
    viz_pos = []
    for key in ("viz", "viz2", "viz3"):
        if spec.get(key):
            pos = after(spec[key]["after"])
            viz_pos.append(pos)
            inserts.append((pos, 2, viz_html(spec[key], srcs)))
            counts[spec[key]["type"]] = counts.get(spec[key]["type"], 0) + 1
    if spec.get("quote"):
        cand = [section_end(i) for i in h2s[1:]]
        cand = [c for c in cand if c not in viz_pos] or cand
        pos = cand[len(cand) // 2]
        inserts.append((pos, 3, f'<blockquote class="pull reveal"><p>{e(spec["quote"])}</p></blockquote>\n'))
        counts["quote"] = 1
    for pos, _, h in sorted(inserts, key=lambda x: (-x[0], -x[1])):
        body_html = body_html[:pos] + h + body_html[pos:]
    return body_html, toc, counts


# ---------------------------------------------------------------- page parts
def head(title, desc, canonical, og_type, jsonld, published=False, og=None, og_alt=None, preload=None):
    article_meta = (f'    <meta property="article:published_time" content="{DATE}" />\n'
                    f'    <meta property="article:modified_time" content="{DATE}" />\n'
                    f'    <meta property="article:author" content="Billboard Slots" />\n') if published else ""
    og_img = og or OG_IMAGE
    og_type_img = "image/jpeg" if og else "image/png"
    alt = og_alt or "Billboard Slots: brand products placed in creator videos"
    pre = (f'    <link rel="preload" as="image" href="{preload[1]}" imagesrcset="{preload[0]} 800w, {preload[1]} 1600w" '
           f'imagesizes="(max-width: 1160px) 100vw, 1120px" fetchpriority="high" />\n') if preload else ""
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" href="{BASE}favicon.ico" sizes="any" />
    <link rel="shortcut icon" href="{BASE}favicon.ico" />
    <link rel="icon" type="image/svg+xml" href="{BASE}favicon.svg" />
    <link rel="icon" type="image/png" sizes="48x48" href="{BASE}icon-48.png" />
    <link rel="icon" type="image/png" sizes="32x32" href="{BASE}favicon-32.png" />
    <link rel="icon" type="image/png" sizes="192x192" href="{BASE}icon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="{BASE}apple-touch-icon.png" />
    <link rel="manifest" href="{BASE}site.webmanifest" />
    <link rel="preload" href="{BASE}fonts/inter-latin.ttf" as="font" type="font/ttf" crossorigin />
{pre}    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{canonical}" />
    <meta property="og:type" content="{og_type}" />
    <meta property="og:site_name" content="Billboard Slots" />
    <meta property="og:locale" content="en_GB" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{e(title)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:image" content="{og_img}" />
    <meta property="og:image:secure_url" content="{og_img}" />
    <meta property="og:image:type" content="{og_type_img}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{e(alt)}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{e(title)}" />
    <meta name="twitter:description" content="{e(desc)}" />
    <meta name="twitter:image" content="{og_img}" />
    <meta name="twitter:image:alt" content="{e(alt)}" />
    <meta name="theme-color" content="#8e2fe3" />
{article_meta}    <link rel="stylesheet" href="{BASE}blog/blog.css" />
    <script>document.documentElement.classList.add('js')</script>
    <script src="{BASE}blog/blog.js" defer></script>
    <script type="application/ld+json">
{json.dumps(jsonld, indent=2, ensure_ascii=False)}
    </script>
      <link rel="stylesheet" href="{BASE}ux.css" />
  </head>
  <body>
"""


def header():
    return f"""    <header class="header ux-header">
      <div class="header-inner">
        <a class="brand" href="{BASE}">
          <img class="brand-wordmark" src="{BASE}brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" />
        </a>
        <nav class="nav ux-nav" aria-label="Main">
          <a href="{BASE}for-creators/">Creators</a>
          <a href="{BASE}for-agencies/">Agencies</a>
          <a href="{BASE}tools/">Tools</a>
          <a href="{BASE}pricing/">Pricing</a>
          <a href="{BASE}win-a-slot/">Win a Slot</a>
          <a class="nav-cta ux-cta" href="{BASE}book/">Book Slots</a>
        </nav>
        <a class="ux-head-cta" href="{BASE}book/">Book Slots</a>
        <details class="ux-menu" data-testid="mobile-menu">
          <summary aria-label="Open menu"><span class="ux-menu-bars" aria-hidden="true"></span><span class="ux-menu-text">Menu</span></summary>
          <nav class="ux-menu-panel" aria-label="Mobile">
            <a href="{BASE}for-creators/">Creators</a>
            <a href="{BASE}for-agencies/">Agencies</a>
            <a href="{BASE}tools/">Tools</a>
            <a href="{BASE}pricing/">Pricing</a>
            <a href="{BASE}win-a-slot/">Win a Slot</a>
            <a class="ux-menu-cta" href="{BASE}book/">Book Slots</a>
          </nav>
        </details>
      </div>
    </header>
"""


def footer():
    return """    <section class="ux-cta-strip" aria-labelledby="ux-cta-h" data-testid="conversion-strip">
      <div class="ux-cta-card">
        <div class="ux-cta-copy">
          <h2 id="ux-cta-h">Book a creator billboard slot or list your own</h2>
          <p>Brands and agencies can book creator background slots. Creators can list their slots for free.</p>
        </div>
        <div class="ux-cta-actions">
          <a class="ux-primary" href="/book/">Book Slots</a>
          <a class="ux-outline" href="/list-your-slot/">List Your Slot</a>
        </div>
      </div>
    </section>
    <footer class="footer ux-footer">
      <div class="footer-inner ux-footer-inner">
        <div class="ux-footer-top">
          <div class="ux-footer-brand">
            <a class="brand" href="/">
              <img class="brand-wordmark footer-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" loading="lazy" />
            </a>
            <p>Digital Creator Content Billboard Slots for creators, influencers, agencies and brands.</p>
          </div>
          <nav class="ux-footer-cols" aria-label="Footer">
            <div class="ux-footer-col">
              <h2>Interactive Tools</h2>
              <ul>
              <li><a href="/tools/slot-preview-mockup/">Slot Preview Mockup</a></li>
              <li><a href="/tools/sponsorship-calculator/">Sponsorship Calculator</a></li>
              <li><a href="/tools/media-kit-generator/">Media Kit Generator</a></li>
              <li><a href="/tools/dooh-vs-creator-calculator/">DOOH vs. Creator Calculator</a></li>
              <li><a href="/tools/agency-campaign-planner/">Agency Campaign Planner</a></li>
              <li><a href="/embed/">Embeddable Widgets</a></li>
              </ul>
            </div>
            <div class="ux-footer-col">
              <h2>For Creators</h2>
              <ul>
              <li><a href="/for-creators/">Creators Guide</a></li>
              <li><a href="/rates/">Rate Benchmarks (36)</a></li>
              <li><a href="/sponsors/">Sponsor Directory (46)</a></li>
              <li><a href="/templates/">Free Templates (16)</a></li>
              <li><a href="/tools/pitch-email-generator/">Pitch Email Generator</a></li>
              <li><a href="/niches/">Niches</a></li>
              </ul>
            </div>
            <div class="ux-footer-col">
              <h2>For Agencies &amp; Brands</h2>
              <ul>
              <li><a href="/for-agencies/">Agency Hub</a></li>
              <li><a href="/for-agencies/#ag-pb-h">Agency Playbooks</a></li>
              <li><a href="/digital-billboards/">Digital Billboard Funnel (50 Cities)</a></li>
              <li><a href="/industries/">Industry Buying Guides (18)</a></li>
              <li><a href="/compare/">Ad Comparisons (19)</a></li>
              <li><a href="/for-brands/">Brands Guide</a></li>
              </ul>
            </div>
            <div class="ux-footer-col">
              <h2>Resources</h2>
              <ul>
              <li><a href="/creator-billboard-slots/">Digital Creator Content Billboard Slots</a></li>
              <li><a href="/blog/">Blog</a></li>
              <li><a href="/glossary/">Glossary</a></li>
              <li><a href="/whitepaper/">Whitepaper</a></li>
              <li><a href="/pricing/">Pricing</a></li>
              <li><a href="/book/">Book Slots</a></li>
              <li><a href="/list-your-slot/">List Your Slot</a></li>
              <li><a href="/win-a-slot/">Win a Slot</a></li>
              </ul>
            </div>
          </nav>
        </div>
        <div class="ux-footer-bottom">
          <div>AI brand placement for creators and influencers</div>
        </div>
      </div>
    </footer>
      <script>
    (function () {
      var d = document.querySelector('details.ux-menu');
      if (!d) return;
      document.addEventListener('click', function (e) { if (d.open && !d.contains(e.target)) d.open = false; });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.open) { d.open = false; d.querySelector('summary').focus(); } });
    })();
    </script>
  </body>
</html>
"""


def card(p, featured=False, eager=False):
    cls = "post-card featured" if featured else "post-card"
    s800, s1600, _ = img_paths(p["slug"])
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    sizes = "(max-width: 960px) 100vw, 620px" if featured else "(max-width: 640px) 100vw, (max-width: 960px) 50vw, 360px"
    return f"""      <a class="{cls}" href="{BASE}blog/{p["slug"]}/">
        <div class="thumb"><img src="{s800}" srcset="{s800} 800w, {s1600} 1600w" sizes="{sizes}" width="800" height="450" alt="{e(p["alt"])}" {load} decoding="async" /></div>
        <div class="pc-body">
          <div class="cat">{e(p["category"])}</div>
          <h2>{e(p["title"])}</h2>
          <p>{e(p["description"])}</p>
          <div class="meta"><time datetime="{post_date(p)[0]}">{post_date(p)[1]}</time><span>·</span><span>{p["minutes"]} min read</span></div>
        </div>
      </a>"""


def org():
    return {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Billboard Slots", "url": f"{SITE}/",
            "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512}}


def main():
    posts = [parse(p) for p in sorted(SRC.glob("*.md"))]
    by_slug = {p["slug"]: p for p in posts}
    for p in posts:
        p["words"] = plain_words(p["body"])
        p["minutes"] = max(1, round(p["words"] / 220))
        p["alt"] = hero_alt(p["n"])
        for f in ("hero-800.webp", "hero-1600.webp", "og.jpg"):
            if not (OUT / "img" / p["slug"] / f).exists():
                raise SystemExit(f"missing image {p['slug']}/{f}: run gen_heroes.py")

    # index
    canonical = f"{SITE}/blog/"
    ld = {"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "Blog", "@id": canonical + "#blog", "name": "Billboard Slots Blog", "url": canonical,
         "description": "Articles on product placement in creator content and the future of advertising.",
         "inLanguage": "en", "publisher": {"@id": f"{SITE}/#organization"},
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}/",
                       "datePublished": post_date(p)[0], "image": img_paths(p["slug"])[2]} for p in posts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": canonical}]}]}
    f0 = img_paths(posts[0]["slug"])
    parts = [head("Billboard Slots Magazine: Billboards, DOOH, Digital Advertising, Viral Content & Film Product Placement",
                  "In-depth magazine guides on digital billboards, DOOH, Billboard Slots, digital advertising, viral campaigns, and product placement in film and creator video.",
                  canonical, "website", ld), header()]
    parts.append('    <main class="wrap">\n      <div class="blog-head">\n        <div class="eyebrow">Blog</div>\n'
                 '        <h1>Product placement in creator content</h1>\n'
                 f'        <p>Why placing products inside creator videos is becoming a core part of advertising, and how to do it well. {len(posts)} articles.</p>\n      </div>\n')
    groups = []
    for p in posts:
        g = p.get("group") or "Articles"
        if g not in groups:
            groups.append(g)
    slug_id = lambda g: re.sub(r"[^a-z0-9]+", "-", g.lower()).strip("-")
    parts.append('      <nav class="topic-nav" aria-label="Blog topics">\n')
    for g in groups:
        n = sum(1 for p in posts if (p.get("group") or "Articles") == g)
        parts.append(f'        <a href="#{slug_id(g)}">{e(g)} <span>{n}</span></a>\n')
    parts.append("      </nav>\n")
    parts.append('      <section class="topic" aria-labelledby="featured-h">\n')
    parts.append('        <h2 id="featured-h" class="topic-title">Featured</h2>\n')
    parts.append('      <div class="post-grid">\n')
    parts.append(card(posts[0], featured=True, eager=True) + "\n")
    parts.append("      </div>\n      </section>\n")
    for g in groups:
        members = [p for p in posts[1:] if (p.get("group") or "Articles") == g]
        if not members:
            continue
        parts.append(f'      <section class="topic reveal" aria-labelledby="{slug_id(g)}">\n')
        parts.append(f'        <h2 id="{slug_id(g)}" class="topic-title">{e(g)}</h2>\n')
        parts.append('      <div class="post-grid">\n')
        for p in members:
            parts.append(card(p) + "\n")
        parts.append("      </div>\n      </section>\n")
    parts.append("    </main>\n")
    parts.append(footer())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text("".join(parts), encoding="utf-8")

    totals = {}
    for p in posts:
        body = markdown.markdown(p["body"], extensions=["tables"])
        body = body.replace("<table>", '<div class="table-wrap reveal"><table>').replace("</table>", "</table></div>")
        srcs = sources(p["body"])
        body, toc, counts = enrich(body, p, srcs)
        for k, v in counts.items():
            totals[k] = totals.get(k, 0) + v
        p["visuals"] = sum(1 for k, v in counts.items() if v)
        canonical = f"{SITE}/blog/{p['slug']}/"
        s800, s1600, og = img_paths(p["slug"])
        ld = {"@context": "https://schema.org", "@graph": [
            org(),
            {"@type": "Article", "@id": canonical + "#article", "headline": p["title"],
             "description": p["description"], "datePublished": post_date(p)[0], "dateModified": post_date(p)[0],
             "mainEntityOfPage": {"@type": "WebPage", "@id": canonical}, "url": canonical,
             "image": [{"@type": "ImageObject", "url": og, "width": 1200, "height": 630},
                       {"@type": "ImageObject", "url": SITE + s1600, "width": 1600, "height": 900}],
             "thumbnailUrl": SITE + s800,
             "wordCount": p["words"], "timeRequired": f"PT{p['minutes']}M", "inLanguage": "en", "articleSection": p["category"],
             "author": {"@id": f"{SITE}/#organization"},
             "publisher": {"@id": f"{SITE}/#organization"},
             "isPartOf": {"@type": "Blog", "@id": f"{SITE}/blog/#blog", "name": "Billboard Slots Blog"},
             "citation": [u for _, u in srcs]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": canonical}]},
            {"@type": "FAQPage", "@id": canonical + "#faq", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                for q, ans in POST_EXTRAS[p["slug"]]["faq"]]}]}
        _x = POST_EXTRAS[p["slug"]]
        faq_html = "".join(f'              <details class="post-faq-item"><summary>{e(q)}</summary><p>{e(ans)}</p></details>\n' for q, ans in _x["faq"])
        guides_html = "".join(f'                <li><a href="{h}">{e(LANDING[h])}</a></li>\n' for h in _x["links"])
        toc_items = "".join(f'<li><a href="#{sid}">{e(t)}</a></li>' for sid, t in toc)
        parts = [head(p.get("seo_title") or p["title"], p["description"], canonical, "article", ld, published=True,
                      og=og, og_alt=p["alt"], preload=(s800, s1600)), header()]
        parts.append(f"""    <div class="progress" aria-hidden="true"><span></span></div>
    <main class="wrap wrap-post">
      <article>
        <header class="post-head">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{BASE}">Home</a> / <a href="{BASE}blog/">Blog</a> / {e(p["category"])}</nav>
          <div class="chip">{e(p["category"])}</div>
          <h1>{e(p["title"])}</h1>
          <p class="deck">{e(p["description"])}</p>
          <div class="byline"><img src="{BASE}icon-192.png" width="32" height="32" alt="Billboard Slots logo" /><span>By <strong>Billboard Slots</strong></span><span>·</span><time datetime="{post_date(p)[0]}">{post_date(p)[1]}</time><span>·</span><span>{p["minutes"]} min read</span></div>
        </header>
        <figure class="post-hero">
          <img src="{s1600}" srcset="{s800} 800w, {s1600} 1600w" sizes="(max-width: 1160px) 100vw, 1120px" width="1600" height="900" alt="{e(p["alt"])}" loading="eager" fetchpriority="high" decoding="async" />
        </figure>
        <div class="post-layout">
          <nav class="toc-desk" aria-label="Contents"><div class="toc-h">Contents</div><ol>{toc_items}</ol></nav>
          <div class="post-main">
            <details class="toc-mob"><summary>Contents</summary><ol>{toc_items}</ol></details>
            <div class="article-body">
{body}
            </div>
            <section class="post-faq reveal" aria-labelledby="faq-h">
              <h2 id="faq-h">Frequently asked questions</h2>
{faq_html}            </section>
            <nav class="post-guides reveal" aria-labelledby="guides-h">
              <h2 id="guides-h">Related guides</h2>
              <ul>
{guides_html}              </ul>
            </nav>
            <aside class="article-cta reveal">
              <div>
                <h2>Place a product into your own clip</h2>
                <p>Upload a video and a product image. Billboard Slots picks a stable scene, places the product and renders the finished video.</p>
              </div>
              <a class="btn" href="{BASE}#try">Try Billboard Slots</a>
            </aside>
""")
        if srcs:
            parts.append('            <section class="sources" aria-labelledby="sources-h">\n              <h2 id="sources-h">Sources</h2>\n              <ol>\n')
            for label, url in srcs:
                dom = urlparse(url).netloc.replace("www.", "")
                parts.append(f'                <li><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a><span class="dom">{e(dom)}</span></li>\n')
            parts.append("              </ol>\n            </section>\n")
        parts.append("          </div>\n        </div>\n")
        rel = [by_slug[s] for s in p["related"] if s in by_slug][:3]
        if rel:
            parts.append('        <section class="related reveal" aria-labelledby="related-h">\n          <h2 id="related-h">Related posts</h2>\n          <div class="post-grid">\n')
            for r in rel:
                parts.append(card(r) + "\n")
            parts.append("          </div>\n        </section>\n")
        parts.append("      </article>\n    </main>\n")
        parts.append(footer())
        d = OUT / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text("".join(parts), encoding="utf-8")

    sm_path = ROOT / "client" / "public" / "sitemap.xml"
    existing_non_blog = []
    if sm_path.exists():
        old_xml = sm_path.read_text(encoding="utf-8")
        for m_url in re.finditer(r"  <url>\s*<loc>(.*?)</loc>.*?</url>", old_xml, re.S):
            loc = m_url.group(1).strip()
            if "/blog/" not in loc or loc == f"{SITE}/blog/":
                existing_non_blog.append((loc, m_url.group(0)))
    seen_locs = set()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for loc, block in existing_non_blog:
        if loc in seen_locs:
            continue
        seen_locs.add(loc)
        if loc == f"{SITE}/blog/":
            sm += ["  <url>", f"    <loc>{loc}</loc>", "    <lastmod>2026-12-28</lastmod>", "  </url>"]
        else:
            sm.append(block)
    for base_u in (f"{SITE}/", f"{SITE}/blog/", f"{SITE}/whitepaper/"):
        if base_u not in seen_locs:
            seen_locs.add(base_u)
            sm += ["  <url>", f"    <loc>{base_u}</loc>", "    <lastmod>2026-12-28</lastmod>", "  </url>"]
    for p in posts:
        u = f"{SITE}/blog/{p['slug']}/"
        if u in seen_locs:
            continue
        seen_locs.add(u)
        pd = post_date(p)[0]
        sm += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{pd}</lastmod>",
               "    <image:image>", f"      <image:loc>{SITE}{img_paths(p['slug'])[1]}</image:loc>", "    </image:image>",
               "  </url>"]
    sm.append("</urlset>")
    sm_path.write_text("\n".join(sm) + "\n", encoding="utf-8")

    for p in posts:
        print(f"{p['words']:5d} words  {p['minutes']:2d} min  visuals {p['visuals']}  {p['slug']}")
    print("visual totals:", totals)


if __name__ == "__main__":
    main()
