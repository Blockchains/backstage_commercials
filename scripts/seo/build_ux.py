#!/usr/bin/env python3
"""UX/UI shell pass for Billboard Slots static pages.

Run after build_traffic.py, build_growth.py, build_agency_dooh.py and build_100x.py.
Applies to every static page except the pre-existing whitepaper and the three
bare embeddable widget frames:
  * unified sticky header with 5 top-level links, primary CTA and mobile menu
  * unified 4-column footer
  * contextual conversion strip above the footer
  * /ux.css stylesheet link
  * repairs list items / breadcrumbs that earlier footer wiring injected links into
Idempotent: safe to run repeatedly.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "client" / "public"
SKIP = {PUB / "whitepaper" / "index.html"}
EMBEDS = {PUB / "embed" / n / "index.html" for n in ("rate-calculator", "sponsor-badge", "dooh-compare")}

NAV = [("/for-creators/", "Creators"), ("/for-agencies/", "Agencies"), ("/digital-billboards/", "Digital Billboards"),
       ("/tools/", "Tools"), ("/rates/", "Rates")]
CTA = ("/tools/slot-preview-mockup/", "Preview a Slot")

FOOTER_COLS = [
    ("Interactive Tools", [
        ("/tools/slot-preview-mockup/", "Slot Preview Mockup"),
        ("/tools/sponsorship-calculator/", "Sponsorship Calculator"),
        ("/tools/media-kit-generator/", "Media Kit Generator"),
        ("/tools/dooh-vs-creator-calculator/", "DOOH vs. Creator Calculator"),
        ("/tools/agency-campaign-planner/", "Agency Campaign Planner"),
        ("/embed/", "Embeddable Widgets"),
    ]),
    ("For Creators", [
        ("/for-creators/", "Creators Guide"),
        ("/rates/", "Rate Benchmarks (36)"),
        ("/sponsors/", "Sponsor Directory (46)"),
        ("/templates/", "Free Templates (16)"),
        ("/tools/pitch-email-generator/", "Pitch Email Generator"),
        ("/niches/", "Niches"),
    ]),
    ("For Agencies &amp; Brands", [
        ("/for-agencies/", "Agency Hub"),
        ("/for-agencies/#ag-pb-h", "Agency Playbooks"),
        ("/digital-billboards/", "Digital Billboard Funnel (50 Cities)"),
        ("/industries/", "Industry Buying Guides (18)"),
        ("/compare/", "Ad Comparisons (19)"),
        ("/for-brands/", "Brands Guide"),
    ]),
    ("Resources", [
        ("/creator-billboard-slots/", "Digital Creator Content Billboard Slots"),
        ("/blog/", "Blog"),
        ("/glossary/", "Glossary"),
        ("/whitepaper/", "Whitepaper"),
    ]),
]


def page_path(f):
    rel = f.relative_to(PUB).parent.as_posix()
    return "/" if rel == "." else f"/{rel}/"


def current(href, path):
    base = href.split("#")[0]
    if base == "/for-creators/":
        return path.startswith(("/for-creators/", "/niches/", "/sponsors/", "/templates/", "/platforms/", "/verticals/"))
    if base == "/for-agencies/":
        return path.startswith(("/for-agencies/", "/industries/"))
    return path.startswith(base)


def header(path):
    def cur(h):
        return ' aria-current="page"' if current(h, path) else ""
    desk = "\n".join(f'          <a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    mob = "\n".join(f'            <a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    return f"""    <header class="header ux-header">
      <div class="header-inner">
        <a class="brand" href="/">
          <img class="brand-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" />
        </a>
        <nav class="nav ux-nav" aria-label="Main">
{desk}
          <a class="nav-cta ux-cta" href="{CTA[0]}">{CTA[1]}</a>
        </nav>
        <a class="ux-head-cta" href="{CTA[0]}">{CTA[1]}</a>
        <details class="ux-menu" data-testid="mobile-menu">
          <summary aria-label="Open menu"><span class="ux-menu-bars" aria-hidden="true"></span><span class="ux-menu-text">Menu</span></summary>
          <nav class="ux-menu-panel" aria-label="Mobile">
{mob}
            <a class="ux-menu-cta" href="{CTA[0]}">{CTA[1]}</a>
          </nav>
        </details>
      </div>
    </header>"""


def footer():
    cols = []
    for title, links in FOOTER_COLS:
        items = "\n".join(f'              <li><a href="{h}">{t}</a></li>' for h, t in links)
        cols.append(f"""            <div class="ux-footer-col">
              <h2>{title}</h2>
              <ul>
{items}
              </ul>
            </div>""")
    cols_html = "\n".join(cols)
    return f"""    <footer class="footer ux-footer">
      <div class="footer-inner ux-footer-inner">
        <div class="ux-footer-top">
          <div class="ux-footer-brand">
            <a class="brand" href="/">
              <img class="brand-wordmark footer-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" loading="lazy" />
            </a>
            <p>Digital Creator Content Billboard Slots for creators, influencers, agencies and brands.</p>
          </div>
          <nav class="ux-footer-cols" aria-label="Footer">
{cols_html}
          </nav>
        </div>
        <div class="ux-footer-bottom">
          <div>AI brand placement for creators and influencers</div>
        </div>
      </div>
    </footer>"""


AGENCY = ("Ready to pitch or compare a Creator Billboard campaign?",
          "See how a street digital billboard budget compares with creator background slots, then plan the campaign.",
          ("/tools/dooh-vs-creator-calculator/", "Compare DOOH vs. Creator ROI"),
          ("/tools/agency-campaign-planner/", "Open Agency Campaign Planner"))
CREATOR = ("Turn this into your next paid brand deal",
           "Preview the brand in your background, then build a media kit that shows sponsors exactly what they get.",
           ("/tools/slot-preview-mockup/", "Preview a Billboard Slot"),
           ("/tools/media-kit-generator/", "Build Free Media Kit (PNG/PDF)"))
DEFAULT = ("See your brand in a creator video background",
           "Preview a background billboard slot in seconds, then compare it with other ad channels.",
           ("/tools/slot-preview-mockup/", "Preview a Billboard Slot"),
           ("/tools/dooh-vs-creator-calculator/", "Compare DOOH vs. Creator ROI"))

TOOL_NEXT = {
    "/tools/": [("Preview a Billboard Slot", "/tools/slot-preview-mockup/"), ("Open the Sponsorship Calculator", "/tools/sponsorship-calculator/")],
    "/tools/slot-preview-mockup/": [("Calculate your sponsorship rate", "/tools/sponsorship-calculator/"), ("Compare DOOH vs. Creator ROI", "/tools/dooh-vs-creator-calculator/")],
    "/tools/sponsorship-calculator/": [("Build your media kit (PNG/PDF)", "/tools/media-kit-generator/"), ("Preview a Billboard Slot", "/tools/slot-preview-mockup/")],
    "/tools/creator-rate-calculator/": [("Open the Sponsorship Calculator", "/tools/sponsorship-calculator/"), ("Build your media kit (PNG/PDF)", "/tools/media-kit-generator/")],
    "/tools/media-kit-generator/": [("Write your pitch email", "/tools/pitch-email-generator/"), ("Preview a Billboard Slot", "/tools/slot-preview-mockup/")],
    "/tools/pitch-email-generator/": [("Build your media kit (PNG/PDF)", "/tools/media-kit-generator/"), ("Preview a Billboard Slot", "/tools/slot-preview-mockup/")],
    "/tools/dooh-vs-creator-calculator/": [("Open the Agency Campaign Planner", "/tools/agency-campaign-planner/"), ("Preview a Billboard Slot", "/tools/slot-preview-mockup/")],
    "/tools/agency-campaign-planner/": [("Generate a brief and IO", "/tools/agency-brief-generator/"), ("Compare DOOH vs. Creator ROI", "/tools/dooh-vs-creator-calculator/")],
    "/tools/agency-brief-generator/": [("Open the Agency Campaign Planner", "/tools/agency-campaign-planner/"), ("Preview a Billboard Slot", "/tools/slot-preview-mockup/")],
}


def strip(path):
    if path.startswith("/tools/"):
        nxt = TOOL_NEXT.get(path, TOOL_NEXT["/tools/"])
        title = "Next step: keep building your pitch" if path != "/tools/" else "Start with a preview"
        text = "Chain the free tools: preview the slot, price it, then package it in a media kit or brief."
        (p_label, p_href), (s_label, s_href) = nxt
        primary, secondary = (p_href, p_label), (s_href, s_label)
    elif path.startswith(("/digital-billboards/", "/for-agencies/", "/industries/")):
        title, text, primary, secondary = AGENCY
    elif path.startswith(("/rates/", "/sponsors/", "/niches/", "/templates/")):
        title, text, primary, secondary = CREATOR
    else:
        title, text, primary, secondary = DEFAULT
    return f"""    <section class="ux-cta-strip" aria-labelledby="ux-cta-h" data-testid="conversion-strip">
      <div class="ux-cta-card">
        <div class="ux-cta-copy">
          <h2 id="ux-cta-h">{title}</h2>
          <p>{text}</p>
        </div>
        <div class="ux-cta-actions">
          <a class="ux-primary" href="{primary[0]}">{primary[1]}</a>
          <a class="ux-outline" href="{secondary[0]}">{secondary[1]}</a>
        </div>
      </div>
    </section>
"""


HEADER_RE = re.compile(r'[ ]*<header class="header[^"]*">.*?</header>', re.S)
FOOTER_RE = re.compile(r'[ ]*<footer class="footer[^"]*">.*?</footer>', re.S)
STRIP_RE = re.compile(r'[ ]*<section class="ux-cta-strip".*?</section>\n', re.S)
CSS_LINK = '    <link rel="stylesheet" href="/ux.css" />\n'


def repair_injections(s):
    """Undo footer links that earlier wiring inserted into list items and breadcrumbs."""
    head, sep, tail = s.partition("<footer")
    def fix_li(m):
        block = m.group(0)
        first = re.match(r"<li>\s*(<a [^>]*>.*?</a>)", block, re.S)
        return f"<li>{first.group(1)}</li>" if first else block
    head = re.sub(r"<li>(?:(?!</li>).)*?\n          <a href=.*?</li>", fix_li, head, flags=re.S)
    def fix_crumbs(m):
        block = m.group(0)
        lines = [ln for ln in block.split("\n") if not re.match(r"^\s*<a href=\"[^\"]+\">[^<]*</a>\s*$", ln)]
        out = "\n".join(lines)
        # an injected link that shares a line with the trailing crumb text
        out = re.sub(r'(<a href="/compare/">Comparisons</a>)\n\s*<a href="/creator-billboard-slots/">Creator billboard slots</a> / ', r"\1 / ", out)
        return out
    head = re.sub(r"<nav class=\"crumbs\".*?</nav>", fix_crumbs, head, flags=re.S)
    return head + sep + tail


def wrap_tables(s):
    """Wrap bare tables in a horizontal scroll container (idempotent)."""
    out = []
    pos = 0
    for m in re.finditer(r"<table\b.*?</table>", s, re.S):
        before = s[max(0, m.start() - 200):m.start()]
        out.append(s[pos:m.start()])
        if re.search(r'<div class="[^"]*(wrap|scroll)[^"]*"[^>]*>\s*$', before):
            out.append(m.group(0))
        else:
            out.append('<div class="ux-scroll">' + m.group(0) + "</div>")
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)


MENU_JS = """    <script>
    (function () {
      var d = document.querySelector('details.ux-menu');
      if (!d) return;
      document.addEventListener('click', function (e) { if (d.open && !d.contains(e.target)) d.open = false; });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.open) { d.open = false; d.querySelector('summary').focus(); } });
    })();
    </script>
"""


def process(f):
    s = f.read_text(encoding="utf-8")
    o = s
    path = page_path(f)
    s = repair_injections(s)
    if "/ux.css" not in s:
        s = s.replace("</head>", CSS_LINK + "  </head>", 1)
    if HEADER_RE.search(s):
        s = HEADER_RE.sub(lambda m: header(path), s, count=1)
    s = STRIP_RE.sub("", s)
    if FOOTER_RE.search(s):
        s = FOOTER_RE.sub(lambda m: strip(path) + footer(), s, count=1)
    s = wrap_tables(s)
    if 'details.ux-menu' not in s and "</body>" in s:
        s = s.replace("</body>", MENU_JS + "  </body>", 1)
    if s != o:
        f.write_text(s, encoding="utf-8")
        return True
    return False


def main():
    n = 0
    total = 0
    for f in sorted(PUB.rglob("*.html")):
        if f in SKIP or f in EMBEDS:
            continue
        total += 1
        n += process(f)
    print(f"ux shell: {total} pages, {n} updated")


if __name__ == "__main__":
    main()
