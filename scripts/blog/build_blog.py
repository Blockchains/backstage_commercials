#!/usr/bin/env python3
"""Build the static Billboard Slots blog: /blog/ index and /blog/<slug>/ post pages.

Reads Markdown sources from scripts/blog/posts/*.md (front matter + body) and writes
static HTML into client/public/blog/, which Vite copies into the build unchanged.
Also regenerates client/public/sitemap.xml.
"""
import html
import json
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "scripts" / "blog" / "posts"
OUT = ROOT / "client" / "public" / "blog"
BASE = "/"
SITE = "https://billboardslots.com"
OG_IMAGE = "https://billboardslots.com/og-image.png"
DATE = "2026-12-15"
DATE_HUMAN = "15 December 2026"


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta = {}
    for line in m.group(1).splitlines():
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    meta["body"] = m.group(2).strip()
    meta["related"] = [s.strip() for s in meta.get("related", "").split(",") if s.strip()]
    return meta


def plain_words(md):
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    t = re.sub(r"[#*|`>-]", " ", t)
    return len(t.split())


def sources(md):
    seen = []
    for label, url in re.findall(r"\[([^\]]+)\]\(<?(https?://(?:[^()\s>]|\([^()\s]*\))+)>?\)", md):
        if url not in [u for _, u in seen]:
            seen.append((label, url))
    return seen


def head(title, desc, canonical, og_type, jsonld, published=False):
    article_meta = (f'    <meta property="article:published_time" content="{DATE}" />\n'
                    f'    <meta property="article:modified_time" content="{DATE}" />\n') if published else ""
    e = html.escape
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" href="{BASE}favicon.ico" sizes="16x16 32x32 48x48" />
    <link rel="icon" type="image/png" sizes="16x16" href="{BASE}favicon-16.png" />
    <link rel="icon" type="image/png" sizes="32x32" href="{BASE}favicon-32.png" />
    <link rel="icon" type="image/png" sizes="192x192" href="{BASE}icon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="{BASE}apple-touch-icon.png" />
    <link rel="manifest" href="{BASE}site.webmanifest" />
    <link rel="preload" href="{BASE}fonts/inter-latin.ttf" as="font" type="font/ttf" crossorigin />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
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
    <meta property="og:image" content="{OG_IMAGE}" />
    <meta property="og:image:secure_url" content="{OG_IMAGE}" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Billboard Slots: place products into film scenes, naturally" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{e(title)}" />
    <meta name="twitter:description" content="{e(desc)}" />
    <meta name="twitter:image" content="{OG_IMAGE}" />
    <meta name="twitter:image:alt" content="Billboard Slots: place products into film scenes, naturally" />
    <meta name="theme-color" content="#8e2fe3" />
{article_meta}    <link rel="stylesheet" href="{BASE}blog/blog.css" />
    <script type="application/ld+json">
{json.dumps(jsonld, indent=2, ensure_ascii=False)}
    </script>
  </head>
  <body>
"""


def header():
    return f"""    <header class="header">
      <div class="header-inner">
        <a class="brand" href="{BASE}">
          <img class="brand-wordmark" src="{BASE}brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" />
        </a>
        <nav class="nav" aria-label="Main">
          <a href="{BASE}#how">How it works</a>
          <a href="{BASE}#features">Features</a>
          <a class="nav-blog" href="{BASE}blog/" aria-current="page">Blog</a>
          <a class="nav-cta" href="{BASE}#try">Try it</a>
        </nav>
      </div>
    </header>
"""


def footer():
    return f"""    <footer class="footer">
      <div class="footer-inner">
        <a class="brand" href="{BASE}">
          <img class="brand-wordmark footer-wordmark" src="{BASE}brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" loading="lazy" />
        </a>
        <div class="footer-links">
          <a href="{BASE}#how">How it works</a>
          <a href="{BASE}#features">Features</a>
          <a href="{BASE}blog/">Blog</a>
          <a href="{BASE}#try">Try it</a>
        </div>
        <div>AI product placement for film and TV</div>
      </div>
    </footer>
  </body>
</html>
"""


def card(p, featured=False):
    e = html.escape
    cls = "post-card featured" if featured else "post-card"
    art = (f'\n        <div class="featured-art"><img src="{BASE}brand/wordmark.png" alt="Billboard Slots" '
           f'width="1177" height="249" loading="lazy" /></div>') if featured else ""
    inner = f"""<div>
          <div class="cat">{e(p["category"])}</div>
          <h2>{e(p["title"])}</h2>
          <p>{e(p["description"])}</p>
          <div class="meta"><time datetime="{DATE}">{DATE_HUMAN}</time><span>·</span><span>{p["minutes"]} min read</span></div>
        </div>{art}"""
    return f'      <a class="{cls}" href="{BASE}blog/{p["slug"]}/">\n        {inner}\n      </a>'


def main():
    posts = [parse(p) for p in sorted(SRC.glob("*.md"))]
    by_slug = {p["slug"]: p for p in posts}
    for p in posts:
        p["words"] = plain_words(p["body"])
        p["minutes"] = max(1, round(p["words"] / 220))

    # index
    canonical = f"{SITE}/blog/"
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/blog/{p['slug']}/", "name": p["title"]}
             for i, p in enumerate(posts)]
    org = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Billboard Slots", "url": f"{SITE}/",
           "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512}}
    ld = {"@context": "https://schema.org", "@graph": [
        org,
        {"@type": "Blog", "@id": canonical + "#blog", "name": "Billboard Slots Blog", "url": canonical,
         "description": "Articles on product placement in creator content and the future of advertising.",
         "inLanguage": "en", "publisher": {"@id": f"{SITE}/#organization"},
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}/",
                       "datePublished": DATE, "image": OG_IMAGE} for p in posts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": canonical}]}]}
    parts = [head("Product Placement in Creator Content Blog | Billboard Slots",
                  "Why product placement in creator content is the future of advertising: ad fatigue, the creator economy, trust, social commerce, AI placement and disclosure.",
                  canonical, "website", ld), header()]
    parts.append('    <main class="wrap">\n      <div class="blog-head">\n        <div class="eyebrow">Blog</div>\n'
                 '        <h1>Product placement in creator content</h1>\n'
                 '        <p>Why placing products inside creator videos is becoming a core part of advertising, and how to do it well.</p>\n      </div>\n')
    groups = []
    for p in posts:
        g = p.get("group") or "Articles"
        if g not in groups:
            groups.append(g)
    slug_id = lambda g: re.sub(r"[^a-z0-9]+", "-", g.lower()).strip("-")
    parts.append('      <nav class="topic-nav" aria-label="Blog topics">\n')
    for g in groups:
        n = sum(1 for p in posts if (p.get("group") or "Articles") == g)
        parts.append(f'        <a href="#{slug_id(g)}">{html.escape(g)} <span>{n}</span></a>\n')
    parts.append("      </nav>\n")
    parts.append('      <section class="topic" aria-labelledby="featured-h">\n')
    parts.append('        <h2 id="featured-h" class="topic-title">Featured</h2>\n')
    parts.append('      <div class="post-grid">\n')
    parts.append(card(posts[0], featured=True) + "\n")
    parts.append("      </div>\n      </section>\n")
    for g in groups:
        members = [p for p in posts[1:] if (p.get("group") or "Articles") == g]
        if not members:
            continue
        parts.append(f'      <section class="topic" aria-labelledby="{slug_id(g)}">\n')
        parts.append(f'        <h2 id="{slug_id(g)}" class="topic-title">{html.escape(g)}</h2>\n')
        parts.append('      <div class="post-grid">\n')
        for p in members:
            parts.append(card(p) + "\n")
        parts.append("      </div>\n      </section>\n")
    parts.append("    </main>\n")
    parts.append(footer())
    (OUT).mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text("".join(parts), encoding="utf-8")

    # posts
    for p in posts:
        body = markdown.markdown(p["body"], extensions=["tables"])
        body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        canonical = f"{SITE}/blog/{p['slug']}/"
        srcs = sources(p["body"])
        org = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Billboard Slots", "url": f"{SITE}/",
               "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512}}
        ld = {"@context": "https://schema.org", "@graph": [
            org,
            {"@type": "Article", "@id": canonical + "#article", "headline": p["title"],
             "description": p["description"], "datePublished": DATE, "dateModified": DATE,
             "mainEntityOfPage": {"@type": "WebPage", "@id": canonical}, "url": canonical,
             "image": {"@type": "ImageObject", "url": OG_IMAGE, "width": 1200, "height": 630},
             "wordCount": p["words"], "inLanguage": "en", "articleSection": p["category"],
             "author": {"@id": f"{SITE}/#organization"},
             "publisher": {"@id": f"{SITE}/#organization"},
             "isPartOf": {"@type": "Blog", "@id": f"{SITE}/blog/#blog", "name": "Billboard Slots Blog"},
             "citation": [u for _, u in srcs]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/"},
                {"@type": "ListItem", "position": 3, "name": p["title"], "item": canonical}]}]}
        e = html.escape
        parts = [head(p.get("seo_title") or p["title"], p["description"], canonical, "article", ld, published=True), header()]
        parts.append(f"""    <main class="wrap">
      <article>
        <div class="article">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="{BASE}">Home</a> / <a href="{BASE}blog/">Blog</a> / {e(p["category"])}</nav>
          <div class="article-head">
            <h1>{e(p["title"])}</h1>
            <p class="deck">{e(p["description"])}</p>
            <div class="article-meta"><span class="cat">{e(p["category"])}</span><time datetime="{DATE}">{DATE_HUMAN}</time><span>·</span><span>{p["minutes"]} min read</span></div>
          </div>
          <div class="article-body">
{body}
          </div>
        </div>
        <aside class="article-cta">
          <div>
            <h2>Place a product into your own clip</h2>
            <p>Upload a video and a product image. Billboard Slots picks a stable scene, places the product and renders the finished video.</p>
          </div>
          <a class="btn" href="{BASE}#try">Try Billboard Slots</a>
        </aside>
""")
        if srcs:
            parts.append('        <section class="sources" aria-labelledby="sources-h">\n          <h2 id="sources-h">Sources</h2>\n          <ol>\n')
            for label, url in srcs:
                parts.append(f'            <li><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a></li>\n')
            parts.append("          </ol>\n        </section>\n")
        rel = [by_slug[s] for s in p["related"] if s in by_slug][:3]
        if rel:
            parts.append('        <section class="related" aria-labelledby="related-h">\n          <h2 id="related-h">Related posts</h2>\n          <div class="post-grid">\n')
            for r in rel:
                parts.append(card(r) + "\n")
            parts.append("          </div>\n        </section>\n")
        parts.append("      </article>\n    </main>\n")
        parts.append(footer())
        d = OUT / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text("".join(parts), encoding="utf-8")

    # sitemap
    urls = [f"{SITE}/", f"{SITE}/blog/"] + [f"{SITE}/blog/{p['slug']}/" for p in posts]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{DATE}</lastmod>", "  </url>"]
    sm.append("</urlset>")
    (ROOT / "client" / "public" / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")

    all_sources = set()
    for p in posts:
        for _, u in sources(p["body"]):
            all_sources.add(u)
        print(f"{p['words']:5d} words  {p['minutes']} min  {p['slug']}")
    print("unique external sources:", len(all_sources))


if __name__ == "__main__":
    main()
