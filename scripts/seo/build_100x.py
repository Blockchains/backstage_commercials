#!/usr/bin/env python3
"""Build the Billboard Slots 100x compounding growth engine:
/tools/slot-preview-mockup/, /embed/ hub and 3 embed widgets; /templates/ hub and 16 templates;
16 ad-channel comparisons under /compare/; /industries/ hub and 18 industry guides; 24 more DOOH city pages
(50 total, rebuilt directory with region filters); llms-full.txt, llms.txt, sitemap, footers, homepage and /tools/ links.
Reuses the shared template from build_traffic.py and city pages from build_agency_dooh.py.
Idempotent: safe to run repeatedly. Run after build_traffic.py, build_growth.py and build_agency_dooh.py."""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_traffic as bt  # noqa: E402
import build_agency_dooh as ad  # noqa: E402
import build_growth as bg  # noqa: E402
import x100_widgets as W  # noqa: E402
import x100_templates as T  # noqa: E402
import x100_content as C  # noqa: E402

ROOT, PUB, SITE = bt.ROOT, bt.PUB, bt.SITE
DATE = "2026-12-21"
e = html.escape
A, table = bt.A, bt.table
LABEL = "Illustrative market planning ranges (not cited studies)."
ul, ol, P = ad.ul, ad.ol, ad.P

MOCK = "/tools/slot-preview-mockup/"
EMBED = "/embed/"
TPL = "/templates/"
IND = "/industries/"
CBS = "/creator-billboard-slots/"
T_DOOH = "/tools/dooh-vs-creator-calculator/"
T_PLAN = "/tools/agency-campaign-planner/"
FA = "/for-agencies/"
PAGES = []
EMBEDS = []


def add(**kw):
    PAGES.append(kw)
    return kw


# ================================================================== cities (50)
REGION_LABEL = {"UK and Ireland": "UK", "North America": "North America", "Europe": "Europe",
                "Middle East, Asia and Pacific": "APAC & LATAM"}
FILTER_REGIONS = ["North America", "UK", "Europe", "APAC & LATAM"]
LATAM = {"sao-paulo", "mexico-city"}


def region_of(c):
    if c[0] in LATAM:
        return "APAC & LATAM"
    return REGION_LABEL.get(c[2], c[2])


def city_directory():
    pills = ['<div class="sp-filters" id="db-filters" aria-label="Filter cities by region">',
             '<div class="sp-filter-row"><span class="sp-filter-label">Region</span><button type="button" class="sp-pill is-on" data-region="">All regions</button>'
             + "".join(f'<button type="button" class="sp-pill" data-region="{e(r)}">{e(r)}</button>' for r in FILTER_REGIONS) + "</div>",
             "</div>",
             '<div class="sp-search"><label class="ad-search-label" for="db-search">Search cities and landmarks</label><input id="db-search" type="search" placeholder="e.g. London or Times Square" autocomplete="off" /></div>',
             '<p class="sp-count-row" id="db-count" role="status"></p>']
    cards = ['<div class="tg-hub-tools" id="db-grid">']
    for c in ad.CITIES:
        s, name, country = c[0], c[1], c[3]
        r = region_of(c)
        cards.append(f'  <a class="tg-tool-card db-card" data-region="{e(r)}" data-name="{e((name + " " + country).lower())}" href="{ad.city_path(s)}"><strong>{e(name)} digital billboards</strong><span>{e(r)} · {e(country)}</span><em>Open →</em></a>')
    cards.append("</div>")
    cards.append('<p class="sp-empty" id="db-empty" hidden>No cities match. Try another region or search term.</p>')
    js = """<script>
(function () {
  var region = '';
  var pills = document.querySelectorAll('#db-filters .sp-pill');
  var search = document.getElementById('db-search');
  function apply() {
    var q = (search.value || '').trim().toLowerCase();
    var n = 0;
    document.querySelectorAll('.db-card').forEach(function (c) {
      var ok = (!region || c.getAttribute('data-region') === region) && (!q || c.getAttribute('data-name').indexOf(q) >= 0);
      c.hidden = !ok; if (ok) n++;
    });
    document.getElementById('db-count').textContent = n + (n === 1 ? ' city or landmark guide' : ' city and landmark guides');
    document.getElementById('db-empty').hidden = n > 0;
  }
  pills.forEach(function (b) {
    b.addEventListener('click', function () {
      region = b.getAttribute('data-region');
      pills.forEach(function (o) { o.classList.toggle('is-on', o === b); });
      apply();
    });
  });
  search.addEventListener('input', apply);
  apply();
})();
</script>"""
    return "\n".join(pills + cards) + "\n" + js


def rebuild_cities():
    hub = ad.db_hub()
    hub["body"] = hub["body"].replace(ad.city_directory(), city_directory())
    assert 'data-region="APAC &amp; LATAM"' in hub["body"]
    pages = [hub] + [ad.city_page(c) for c in ad.CITIES]
    for p in pages:
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(bt.render(p), encoding="utf-8")
    return pages


# ================================================================== mockup + embed hub
def mockup_page():
    return dict(path=MOCK, name="Slot preview mockup generator", chip="Free tool", kind="tool", parent=("/tools/", "Free tools"),
                app="Creator Background Billboard Mockup Generator",
                title="Creator Background Billboard Mockup Generator",
                desc="Preview how a brand billboard slot looks in a creator video frame: pick a studio scene or photo, add brand name, logo and colour, then download a 1280×720 PNG.",
                h1="Creator background billboard mockup generator",
                deck="Preview a brand billboard slot inside a creator video frame and export a pitch-ready 1280×720 PNG.",
                definition="The mockup generator places a brand name, tagline and optional logo as a background billboard slot inside one of six studio scenes or your own photo, so creators, brands and agencies can preview and share the placement.",
                sections=[
                    ("How to use the mockup generator", ol([
                        "Choose a studio scene: podcast studio wall, gaming desk monitor, tech review shelf, kitchen counter, gym wall or minimalist talking-head wall, or upload your own frame.",
                        "Enter the brand name and an optional short tagline, pick a brand accent colour and optionally upload a logo.",
                        "Choose left, center or right placement and adjust the slot size.",
                        "Download the mockup as a 1280×720 PNG or copy a shareable link that restores the scene, text, colour, position and size."])),
                    ("Where mockups help", ul([
                        "<strong>Creators:</strong> attach a mockup to a sponsorship pitch so brands can see the slot.",
                        "<strong>Brands:</strong> check logo size, colour and readability before approving a placement.",
                        "<strong>Agencies:</strong> include mockups in client proposals and approval rounds."])),
                    ("Related tools", P(A("/tools/media-kit-generator/", "Media kit generator") + ", " + A("/tools/pitch-email-generator/", "pitch email generator")
                                        + ", " + A(TPL, "creator and agency templates") + " and " + A(EMBED, "embeddable widgets") + ".")),
                ],
                body=MOCKUP_BODY_FULL, faq=[
                    ("What size is the downloaded mockup?", "The PNG download is 1280×720 pixels, a standard 16:9 video frame size."),
                    ("Can I use my own background?", "Yes. Upload a frame or background photo and the slot is placed on top of it."),
                    ("Does the shareable link include uploaded images?", "No. The link keeps the scene, text, colour, position and size; uploaded photos and logos are not included."),
                    ("Which scenes are included?", "Podcast studio wall, gaming desk monitor, tech review shelf, kitchen counter, gym wall and minimalist talking-head wall."),
                ], related=["/tools/", "/tools/media-kit-generator/", TPL, "/for-brands/"])


MOCKUP_BODY_FULL = W.MOCKUP_BODY + W.MOCKUP_JS + "\n"


def embed_code(path, h, title):
    return (f'<iframe src="{SITE}{path}" width="100%" height="{h}" style="border:0;max-width:420px" '
            f'loading="lazy" title="{title}"></iframe>')


WIDGETS = [
    ("/embed/rate-calculator/", "Sponsorship Rate Estimator", 470, "Estimate sponsored segment and background billboard slot rates from average views and CPM."),
    ("/embed/dooh-compare/", "Digital Billboard vs Creator Billboard Slots", 560, "Compare street digital billboard impressions with creator billboard slot views for the same budget."),
    ("/embed/sponsor-badge/", "Background Billboard Slots Sponsor Badge", 640, "Create a badge showing a creator's background billboard slots are open for sponsors."),
]


def embed_hub():
    blocks = []
    for i, (path, name, h, d) in enumerate(WIDGETS):
        code = embed_code(path, h, name)
        blocks.append(f"""        <section class="lp-calc x-embed" aria-labelledby="ew{i}-h">
          <h2 id="ew{i}-h">{e(name)}</h2>
          <p>{e(d)}</p>
          <div class="x-embed-grid">
            <iframe class="x-embed-frame" src="{path}" height="{h}" loading="lazy" title="{e(name)} preview"></iframe>
            <div>
              <label class="x-code-label" for="ew{i}-code">HTML embed code</label>
              <textarea id="ew{i}-code" class="x-code" rows="5" readonly>{e(code)}</textarea>
              <div class="tg-actions">
                <button type="button" class="tg-btn x-copy" data-target="ew{i}-code">Copy HTML Embed Code</button>
                <a class="tg-btn tg-ghost tg-linkbtn" href="{path}" target="_blank" rel="noopener">Open widget</a>
              </div>
              <p class="tg-status x-copy-status" role="status"></p>
            </div>
          </div>
        </section>""")
    js = """<script>
(function () {
  document.querySelectorAll('.x-copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = document.getElementById(b.getAttribute('data-target'));
      var s = b.closest('div:not(.tg-actions)').querySelector('.x-copy-status');
      var done = function () { s.textContent = 'Embed code copied.'; };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t.value).then(done, function () { t.select(); document.execCommand('copy'); done(); });
      else { t.select(); document.execCommand('copy'); done(); }
    });
  });
})();
</script>
"""
    return dict(path=EMBED, name="Embeddable widgets", chip="Free widgets", kind="collection", parent=("/tools/", "Free tools"),
                title="Free Embeddable Widgets and Creator Sponsor Badges",
                desc="Free embeddable widgets from Billboard Slots: sponsorship rate estimator, digital billboard vs creator slots comparison and a creator sponsor badge.",
                h1="Free embeddable widgets and creator sponsor badges",
                deck="Add a sponsorship rate estimator, a digital billboard comparison or a sponsor badge to your site, media kit or link page.",
                definition="Billboard Slots embeddable widgets are small, responsive tools you can add to any website with a single iframe snippet, each linking back to billboardslots.com.",
                sections=[("How to embed a widget", ol(["Preview the widget below.", "Click Copy HTML Embed Code.", "Paste the code into your website, blog or portfolio HTML where the widget should appear."]))],
                body="\n".join(blocks) + "\n" + js, faq=[
                    ("Are the widgets free to embed?", "Yes. The widgets are free to embed and include a Powered by billboardslots.com link."),
                    ("Do the widgets work on mobile?", "Yes. Each widget is responsive and fits narrow columns and phone screens."),
                    ("Can I customise the sponsor badge?", "Yes. Enter a handle, niche and platform and choose a badge style, then copy the HTML badge snippet."),
                ], related=["/tools/", MOCK, CBS, TPL])


def embed_pages():
    out = []
    for path, title, desc, body, js in W.EMBEDS:
        out.append((path, W.embed_doc(title, desc, path, body, js)))
    return out


# ================================================================== templates
CATS = [("deals", "Creator Deals"), ("agency", "Agency Media Buying"), ("legal", "Contracts & Legal"), ("pitch", "Pitches & Reporting")]
CATNAME = dict(CATS)
TPATH = {t[1]: f"/templates/{t[1]}/" for t in T.TEMPLATES}


def template_directory():
    pills = ['<div class="sp-filters" id="tp-filters" aria-label="Filter templates by category">',
             '<div class="sp-filter-row"><span class="sp-filter-label">Category</span><button type="button" class="sp-pill is-on" data-cat="">All templates</button>'
             + "".join(f'<button type="button" class="sp-pill" data-cat="{k}">{e(n)}</button>' for k, n in CATS) + "</div>", "</div>",
             '<p class="sp-count-row" id="tp-count" role="status"></p>']
    cards = ['<div class="tg-hub-tools" id="tp-grid">']
    for cat, slug, name, summ, *_ in T.TEMPLATES:
        cards.append(f'  <a class="tg-tool-card tp-card" data-cat="{cat}" href="{TPATH[slug]}"><strong>{e(name)}</strong><span>{e(CATNAME[cat])} · {e(summ)}</span><em>Open →</em></a>')
    cards.append("</div>")
    js = """<script>
(function () {
  var cat = '';
  var pills = document.querySelectorAll('#tp-filters .sp-pill');
  function apply() {
    var n = 0;
    document.querySelectorAll('.tp-card').forEach(function (c) { var ok = !cat || c.getAttribute('data-cat') === cat; c.hidden = !ok; if (ok) n++; });
    document.getElementById('tp-count').textContent = n + (n === 1 ? ' template' : ' templates');
  }
  pills.forEach(function (b) { b.addEventListener('click', function () { cat = b.getAttribute('data-cat'); pills.forEach(function (o) { o.classList.toggle('is-on', o === b); }); apply(); }); });
  apply();
})();
</script>"""
    return "\n".join(pills + cards) + "\n" + js


def templates_hub():
    return dict(path=TPL, name="Templates", chip="Free templates", kind="collection",
                title="Free Creator and Agency Sponsorship Templates",
                desc="Free customizable templates for creators and agencies: sponsorship contracts, media kits, rate cards, invoices, insertion orders, pitch emails and checklists.",
                h1="Free creator and agency sponsorship templates",
                deck="Personalize contracts, media kits, rate cards, briefs, pitch emails and checklists, then copy or print them.",
                definition="Billboard Slots templates are ready-to-use documents for creator sponsorships and background billboard slot deals, with fields that fill in names, brands, rates and dates.",
                sections=[("Related tools", P(A(MOCK, "slot preview mockup generator") + ", " + A("/tools/agency-brief-generator/", "agency brief and insertion order generator") + " and " + A(FA, "Billboard Slots for agencies") + "."))],
                body="        <section aria-labelledby=\"tp-h\">\n          <h2 id=\"tp-h\">All templates</h2>\n" + template_directory() + "\n        </section>\n",
                faq=[("Are the templates free?", "Yes. Every template is free to personalize, copy and print."),
                     ("Are the contract templates legal advice?", "No. Contract and disclosure templates are starting points only. Check current rules and get advice where needed."),
                     ("Can I save a template as a PDF?", "Yes. Use Print / Save PDF on any template page; only the template is printed.")],
                related=["/tools/", FA, MOCK, "/for-creators/"])


def fill_defaults(txt):
    return txt.replace("{deliverables}", "[describe deliverables]")


def template_page(t):
    cat, slug, name, summ, covers, text, notes = t
    path = TPATH[slug]
    text = fill_defaults(text)
    is_agency = cat == "agency"
    who_label = "Agency name" if is_agency else "Creator or agency name"
    fields = f"""        <section class="lp-calc x-tpl tg-noprint" aria-labelledby="tf-h">
          <h2 id="tf-h">Personalize this template</h2>
          <div class="x-tpl-fields lp-fields tg-fields">
            <label>{who_label}
              <input id="tp-creator" type="text" maxlength="80" placeholder="{'e.g. Northstar Media Agency' if is_agency else 'e.g. Desk Setup Weekly'}" autocomplete="off" />
            </label>
            <label>Brand name
              <input id="tp-brand" type="text" maxlength="80" placeholder="e.g. Northwind Audio" autocomplete="off" />
            </label>
            <label>Rate or fee <span class="tg-note" style="font-weight:400">optional</span>
              <input id="tp-rate" type="text" maxlength="60" placeholder="e.g. $500 per video" autocomplete="off" />
            </label>
            <label>Dates <span class="tg-note" style="font-weight:400">optional</span>
              <input id="tp-dates" type="text" maxlength="60" placeholder="e.g. 1–31 March" autocomplete="off" />
            </label>
          </div>
          <div class="tg-actions">
            <button type="button" class="tg-btn" id="tp-copy">Copy Template</button>
            <button type="button" class="tg-btn tg-ghost" id="tp-print">Print / Save PDF</button>
          </div>
          <p class="tg-status" id="tp-status" role="status"></p>
        </section>
        <section class="x-tpl-out" aria-label="Template">
          <pre class="x-tpl-text" id="tp-text">{e(text)}</pre>
        </section>
"""
    js = """<script>
(function () {
  var tpl = TEMPLATE_JSON;
  var ids = { creator: 'tp-creator', brand: 'tp-brand', rate: 'tp-rate', dates: 'tp-dates' };
  var ph = { creator: '[Creator or agency name]', brand: '[Brand name]', rate: '[Rate or fee]', dates: '[Dates]' };
  var out = document.getElementById('tp-text');
  function render() {
    var s = tpl;
    Object.keys(ids).forEach(function (k) {
      var v = document.getElementById(ids[k]).value.trim() || ph[k];
      s = s.split('{' + k + '}').join(v);
    });
    out.textContent = s;
  }
  Object.keys(ids).forEach(function (k) { document.getElementById(ids[k]).addEventListener('input', render); });
  document.getElementById('tp-copy').addEventListener('click', function () {
    var st = document.getElementById('tp-status');
    var done = function () { st.textContent = 'Template copied.'; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(out.textContent).then(done, function () { window.prompt('Copy this template', out.textContent); });
    else window.prompt('Copy this template', out.textContent);
  });
  document.getElementById('tp-print').addEventListener('click', function () { window.print(); });
  render();
})();
</script>
""".replace("TEMPLATE_JSON", json.dumps(text).replace("</", "<\\/"))
    others = [x for x in T.TEMPLATES if x[0] == cat and x[1] != slug][:4]
    title = name if len(name + " | Billboard Slots") <= 60 else name
    return dict(path=path, name=name, chip=CATNAME[cat], kind="template", parent=(TPL, "Templates"),
                title=f"{name} (Free)" if len(name) <= 52 else name,
                desc=(f"Free {name} for creators, brands and agencies. Personalize names, rates and dates, then copy or print as PDF." if len(name) < 40
                      else f"Free {name}. Personalize names, rates and dates, then copy or print as PDF."),
                h1=name, deck=summ,
                definition=f"This {name.lower()} covers {covers} Enter your details above the template to fill it in, then copy it or print it as a PDF.",
                sections=[("How to use this template", ul(notes)),
                          ("Related tools and guides", P(A(MOCK, "slot preview mockup generator") + ", " + A("/tools/sponsorship-calculator/", "sponsorship calculator") + ", "
                                                        + A(FA, "Billboard Slots for agencies") + " and " + A(TPL, "all templates") + ".")),
                          ("More templates", ul([A(TPATH[o[1]], o[2]) for o in others] or [A(TPL, "All templates")]))],
                body=fields + js, faq=[
                    (f"Is the {name.lower()} free?", "Yes. It is free to personalize, copy and print."),
                    ("Can I edit the text after copying?", "Yes. Paste it into any document editor and adjust the wording and bracketed items."),
                    ("Is this legal advice?", "No. Templates are practical starting points, not legal advice. Check current rules and get advice where needed."),
                ], related=[TPL, "/tools/", FA, MOCK])


# ================================================================== comparisons
CPATH = {c[0]: f"/compare/{c[0]}/" for c in C.COMPARES}


def compare_page(c):
    slug, other, what, att, ab, mb, eg, tg, lt, best, when_c, when_o = c
    path = CPATH[slug]
    rows = [
        ["What it is", "A brand product or logo placed in the background of creator videos", what],
        ["Attention", "Part of the scene while viewers watch the creator's content", att],
        ["Ad-block resistance", "Part of the video itself", ab],
        ["Minimum budget", "Depends on the creator's package and number of videos", mb],
        ["Evergreen tail", "Videos can keep being watched after publishing", eg],
        ["Targeting", "Creator niche, platform and audience", tg],
        ["Production lead time", "Short once the creator and artwork are agreed; a mockup can be approved first", lt],
        ["Best use case", "Niche reach, ongoing visibility and visual brand presence", best],
    ]
    cbs_name = "Creator background placement" if slug.startswith("creator-") else "Billboard Slots"
    name = f"Billboard Slots vs {other}" if not slug.startswith("creator-") else "Creator background placement vs VFX"
    title = f"{name}: Comparison"
    if len(title) > 60:
        title = name
    others = [o for o in C.COMPARES if o[0] != slug][:3]
    return dict(path=path, name=name, chip="Comparison", kind="compare", parent=("/compare/", "Comparisons"),
                title=title,
                desc=f"{name}: compare attention, ad-block resistance, minimum budget, evergreen tail, targeting, lead time and best use case side by side.",
                h1=f"{name}", deck=f"How Digital Creator Content Billboard Slots compare with {other.lower() if not slug.startswith('creator-') else 'VFX post-production placement'} for brands and agencies.",
                definition=f"{cbs_name} are brand placements in creator video backgrounds. {what}",
                sections=[
                    (f"{name} side by side", f'<p class="rq-label"><strong>{e(LABEL)}</strong></p>' + table(["Factor", "Creator content billboard slots", other], rows)),
                    ("When to use each", ul([f"<strong>Creator billboard slots:</strong> {e(when_c)}.", f"<strong>{e(other)}:</strong> {e(when_o)}.",
                                             "<strong>Together:</strong> many brands combine formats, using creator slots for ongoing presence and other channels for reach or performance."])),
                    ("Compare your own budget", P("Use the " + A(T_DOOH, "DOOH vs creator billboard slots calculator") + " with your own budget and CPM assumptions, plan multi-creator campaigns with the "
                                                 + A(T_PLAN, "agency campaign planner") + ", or preview a placement with the " + A(MOCK, "slot preview mockup generator") + ".")),
                    ("More comparisons", ul([A(CPATH[o[0]], f"Billboard Slots vs {o[1]}" if not o[0].startswith("creator-") else "Creator background placement vs VFX post-production") for o in others] + [A("/compare/", "All comparisons")])),
                ], faq=[
                    (f"What is the main difference between Billboard Slots and {other}?", f"Billboard Slots place the brand inside creator video backgrounds, while {other.lower()} {what[0].lower() + what[1:]}"),
                    (f"Can brands use Billboard Slots alongside {other}?", "Yes. Creator background slots can run alongside other channels as part of a wider media plan."),
                    ("How are creator billboard slots priced?", "Pricing usually depends on the creator's average views, platform, niche, number of videos and any usage rights or exclusivity."),
                    ("Are the comparison points based on a study?", "No. They are general planning guidance. Check current pricing and options with each provider."),
                ], related=[T_DOOH, FA, CBS, "/compare/"])


def expand_compare_hub():
    f = PUB / "compare" / "index.html"
    s = f.read_text(encoding="utf-8")
    marker = '        <div class="article-body lp-body">\n          <h2>Free creator tools</h2>'
    start = "        <!-- 100x comparisons start -->\n"
    end = "        <!-- 100x comparisons end -->\n"
    if start in s:
        s = s[:s.index(start)] + s[s.index(end) + len(end):]
    cards = [start, '        <section aria-labelledby="ch-h">\n          <h2 id="ch-h">Billboard Slots vs other ad channels</h2>\n', '        <div class="tg-hub-tools">']
    for c in C.COMPARES:
        nm = f"Billboard Slots vs {c[1]}" if not c[0].startswith("creator-") else "Creator background placement vs VFX post-production"
        cards.append(f'          <a class="tg-tool-card" href="{CPATH[c[0]]}"><strong>{e(nm)}</strong><span>{e(c[2])}</span><em>Open →</em></a>')
    cards += ["        </div>\n", "        </section>\n", end]
    assert marker in s
    s = s.replace(marker, "\n".join(cards) + "\n" + marker, 1)
    f.write_text(s, encoding="utf-8")


# ================================================================== industries
IPATH = {i[0]: f"/industries/{i[0]}/" for i in C.INDUSTRIES}


def industries_hub():
    cards = bt.hub_cards([(IPATH[i[0]], f"{i[1]} creator billboard slots", i[4]) for i in C.INDUSTRIES])
    return dict(path=IND, name="Industries", chip="Industry guides", kind="collection",
                title="Industry Buying Guides for Creator Billboard Slots",
                desc="Industry buying guides for brands and agencies: best creator background surfaces, formats, planning CPM context, compliance notes and pitch angles.",
                h1="Industry buying guides for creator billboard slots",
                deck="How brands and agencies in 18 industries can plan Digital Creator Content Billboard Slots.",
                definition="Industry buying guides explain which creator background surfaces, formats and platforms suit each vertical, with brand-safety notes and pitch angles.",
                sections=[("Plan a campaign", P(A(T_PLAN, "agency campaign planner") + ", " + A("/sponsors/", "brand sponsor directory") + " and " + A("/rates/", "sponsorship rate benchmarks") + "."))],
                body="        <section aria-labelledby=\"ind-h\">\n          <h2 id=\"ind-h\">Guides by industry</h2>\n" + cards + "        </section>\n",
                faq=[("Who are the industry guides for?", "Brands, agencies and creators planning background billboard slots in a specific vertical."),
                     ("Are the CPM figures from studies?", "No. Any ranges are illustrative market planning ranges (not cited studies).")],
                related=["/sponsors/", "/rates/", T_PLAN, FA])


def industry_page(i):
    slug, name, surfaces, formats, ctx, compliance, angles = i
    path = IPATH[slug]
    others = [o for o in C.INDUSTRIES if o[0] != slug][:3]
    title = f"{name}: Creator Billboard Slots Guide"
    if len(title) > 60:
        title = f"{name} Billboard Slots Guide"
    if len(title) > 60:
        title = f"{name}: Billboard Slots"
    return dict(path=path, name=name, chip="Industry buying guide", kind="industry", parent=(IND, "Industries"),
                title=title,
                desc=f"{name} creator billboard slots: best background surfaces, creator formats, planning CPM context, brand-safety notes and pitch angles for brands and agencies."[:165],
                h1=f"{name}: creator billboard slots buying guide",
                deck=f"How brands and agencies in {name.lower()} can plan background billboard slots in creator videos.",
                definition=f"For {name.lower()} brands, a creator billboard slot is a product or logo placed in the background of relevant creator videos, such as {surfaces[0].lower()} or {surfaces[1].lower()}.",
                sections=[
                    ("Best creator background surfaces", ul([e(x) for x in surfaces]) + P("Preview a placement before approving it with the " + A(MOCK, "slot preview mockup generator") + ".")),
                    ("Creator formats and platforms", ul([e(x) for x in formats])),
                    ("Planning CPM context", f'<p class="rq-label"><strong>{e(LABEL)}</strong></p>'
                     + P(e(ctx)) + P("Use the " + A("/rates/", "sponsorship rate and CPM benchmarks") + " for platform and niche planning ranges, and enter your own views and CPM in the "
                                     + A("/tools/sponsorship-calculator/", "sponsorship calculator") + ".")),
                    ("Brand safety and compliance", ul([e(x) for x in compliance] + ["Disclose paid partnerships clearly, using platform branded-content tools and visible labels where required."])),
                    ("Pitch angles", ul([e(x) for x in angles])),
                    ("Plan and buy", P(A(T_PLAN, "Agency multi-creator campaign planner") + ", " + A("/sponsors/", "brand sponsor directory") + ", " + A(FA, "Billboard Slots for agencies")
                                       + " and " + A("/templates/agency-insertion-order-template/", "agency insertion order template") + ".")),
                    ("Other industry guides", ul([A(IPATH[o[0]], f"{o[1]} creator billboard slots") for o in others] + [A(IND, "All industry guides")])),
                ], faq=[
                    (f"Which creator backgrounds suit {name.lower()} brands?", f"Common options include {surfaces[0].lower()}, {surfaces[1].lower()} and {surfaces[2].lower()}."),
                    (f"Which creator formats work for {name.lower()}?", ", ".join(formats) + "."),
                    ("Are CPM figures on this page from a study?", "No. Planning ranges are illustrative market planning ranges (not cited studies)."),
                    ("Do background placements need disclosure?", "Yes. Paid partnerships should be disclosed in line with platform settings and local rules."),
                ], related=["/sponsors/", "/rates/", T_PLAN, IND])


# ================================================================== wiring
NEW_LINKS = [(TPL, "Templates"), (IND, "Industries"), (EMBED, "Embed widgets"), (MOCK, "Slot mockup generator")]


def add_links():
    n = 0
    anchor = '<a href="/creator-billboard-slots/">Creator billboard slots</a>'
    addl = "\n          ".join(f'<a href="{h}">{t}</a>' for h, t in NEW_LINKS)
    files = list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]
    for f in files:
        if f == PUB / "whitepaper" / "index.html" or PUB / "embed" in f.parents and f.parent != PUB / "embed":
            continue
        s = f.read_text(encoding="utf-8")
        if '<div class="footer-links">' not in s:
            continue
        head, sep, foot = s.partition('<div class="footer-links">')
        if sep and 'href="/templates/"' not in foot and anchor in foot:
            s = head + sep + foot.replace(anchor, anchor + "\n          " + addl, 1)
            f.write_text(s, encoding="utf-8"); n += 1
    app = ROOT / "client" / "src" / "App.jsx"
    s = app.read_text(encoding="utf-8"); o = s
    fa = '<a href={BASE + "creator-billboard-slots/"}>Creator billboard slots</a>'
    if 'BASE + "templates/"' not in s and fa in s:
        s = s.replace(fa, fa + "\n          " + "\n          ".join(f'<a href={{BASE + "{h[1:]}"}}>{t}</a>' for h, t in NEW_LINKS), 1)
    a3 = '            <li><a href={BASE + "creator-billboard-slots/"}>Digital Creator Content Billboard Slots guide</a></li>\n'
    if 'sponsorship templates</a>' not in s and a3 in s:
        s = s.replace(a3, a3 + '            <li><a href={BASE + "templates/"}>Free creator and agency sponsorship templates</a></li>\n'
                      '            <li><a href={BASE + "industries/"}>Industry buying guides for creator billboard slots</a></li>\n'
                      '            <li><a href={BASE + "embed/"}>Free embeddable widgets and sponsor badges</a></li>\n'
                      '            <li><a href={BASE + "tools/slot-preview-mockup/"}>Creator background billboard mockup generator</a></li>\n', 1)
    if s != o:
        app.write_text(s, encoding="utf-8"); n += 1
    # static homepage copy
    idx = ROOT / "client" / "index.html"
    s = idx.read_text(encoding="utf-8"); o = s
    a4 = '<li><a href="/creator-billboard-slots/">Digital Creator Content Billboard Slots</a></li>'
    if 'href="/templates/"' not in s and a4 in s:
        s = s.replace(a4, a4 + '<li><a href="/templates/">Free creator and agency sponsorship templates</a></li><li><a href="/industries/">Industry buying guides</a></li><li><a href="/embed/">Embeddable widgets and sponsor badges</a></li><li><a href="/tools/slot-preview-mockup/">Background billboard mockup generator</a></li>', 1)
    if s != o:
        idx.write_text(s, encoding="utf-8"); n += 1
    return n


def tools_hub():
    f = PUB / "tools" / "index.html"
    s = f.read_text(encoding="utf-8"); o = s
    if 'id="growth-tools-h"' not in s:
        block = ('        <section aria-labelledby="growth-tools-h">\n          <h2 id="growth-tools-h">Mockups, widgets and templates</h2>\n'
                 + bt.hub_cards([(MOCK, "Creator background billboard mockup generator", "Preview a brand billboard slot in one of six studio scenes or your own photo, then download a 1280×720 PNG or copy a shareable link."),
                                 (EMBED, "Free embeddable widgets and sponsor badges", "Embed a sponsorship rate estimator, a digital billboard comparison or a creator sponsor badge with one snippet."),
                                 (TPL, "Free creator and agency templates", "Contracts, media kits, rate cards, invoices, insertion orders, briefs, pitch emails and checklists."),
                                 (IND, "Industry buying guides", "Planning guides for creator billboard slots across 18 industries.")])
                 + "        </section>\n")
        marker = '        <div class="article-body lp-body">\n          <h2>Guides by creator niche</h2>'
        assert marker in s
        s = s.replace(marker, block + marker, 1)
    if s != o:
        f.write_text(s, encoding="utf-8")
    return s != o


FULL_FOOTER = [("/", None)]
FOOTER_SET = [("/rates/", "Sponsorship rates"), ("/sponsors/", "Sponsor directory"), ("/niches/", "Creator niches"),
              ("/compare/", "Comparisons"), ("/for-agencies/", "For agencies"), ("/digital-billboards/", "Digital billboards"),
              (CBS, "Creator billboard slots")] + NEW_LINKS


def normalize_footers():
    """Ensure every site footer carries the full set of section links, in order."""
    n = 0
    rc = '<a href="/tools/creator-rate-calculator/">Rate calculator</a>'
    for f in list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]:
        if f == PUB / "whitepaper" / "index.html":
            continue
        s = f.read_text(encoding="utf-8")
        head, sep, rest = s.partition('<div class="footer-links">')
        if not sep:
            continue
        foot, end, tail = rest.partition("</div>")
        if rc not in foot:
            continue
        lines = [ln for ln in foot.split("\n") if not any(f'<a href="{h}">' in ln for h, _ in FOOTER_SET)]
        idx = next(i for i, ln in enumerate(lines) if rc in ln)
        indent = lines[idx][:len(lines[idx]) - len(lines[idx].lstrip())]
        lines[idx + 1:idx + 1] = [indent + f'<a href="{h}">{t}</a>' for h, t in FOOTER_SET]
        new = head + sep + "\n".join(lines) + end + tail
        if new != s:
            f.write_text(new, encoding="utf-8"); n += 1
    return n


def sitemap(paths):
    return ad.sitemap(paths)


def llms(pages):
    f = PUB / "llms.txt"
    txt = f.read_text(encoding="utf-8")
    start = "## Mockups, embeddable widgets, templates and industry guides"
    if start in txt:
        txt = txt[:txt.index(start)] + txt[txt.index("## Blog"):]
    block = [start, "",
             f"- [Full Billboard Slots reference for AI assistants]({SITE}/llms-full.txt): structured plain-text summary of the category, tools, templates, comparisons, 50 digital billboard city guides, industry guides, rate benchmarks and sponsor directory.", ""]
    for p in pages:
        if p["kind"] in ("tool", "nichehub", "template", "industry"):
            block.append(f"- [{p['h1']}]({SITE}{p['path']}): {p['desc']}")
    for path, name, _, d in WIDGETS:
        block.append(f"- [{name} embed widget]({SITE}{path}): {d}")
    block.append("")
    txt = txt.replace("\n## Blog\n", "\n" + "\n".join(block) + "\n## Blog\n", 1)
    # city count mentions
    txt = txt.replace("26 city", "50 city")
    f.write_text(txt, encoding="utf-8")


def title_of(p):
    m = re.search(r"<title>(.*?)</title>", p.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1).strip()) if m else p.parent.name


def desc_of(p):
    m = re.search(r'<meta name="description" content="(.*?)"', p.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1).strip()) if m else ""


def llms_full():
    L = ["# Billboard Slots: full reference", "",
         "> Billboard Slots (https://billboardslots.com) is an AI brand placement tool for creators, influencers, brands and agencies. It places brand products and logos into videos creators already made.", "",
         "## Category definition", "",
         "Digital Creator Content Billboard Slots are brand products, logos or artwork placed in the background of creator videos: studio walls, desk setups, shelves, podcast backdrops, gaming frames and lifestyle sets. "
         "They are bought by creators, brands and agencies, often per video or as a monthly package, and are a creator-content alternative to street and transit digital billboard (DOOH) slots. "
         f"Definition page: {SITE}{CBS}", "",
         "Any pricing ranges on the site are illustrative market planning ranges (not cited studies).", ""]
    groups = [
        ("Tools", ["tools"]),
        ("Embeddable widgets", ["embed"]),
        ("Templates", ["templates"]),
        ("Comparisons", ["compare"]),
        ("Industry buying guides", ["industries"]),
        ("For agencies", ["for-agencies"]),
        ("Digital billboard city and DOOH guides", ["digital-billboards"]),
        ("Sponsorship rate benchmarks", ["rates"]),
        ("Brand sponsor directory", ["sponsors"]),
        ("Creator niches", ["niches"]),
        ("Guides for creators, brands, platforms and niches", ["for-creators", "for-brands", "platforms", "verticals", "glossary", "creator-billboard-slots"]),
        ("Blog", ["blog"]),
    ]
    for title, dirs in groups:
        L += [f"## {title}", ""]
        for d in dirs:
            base = PUB / d
            if not base.exists():
                continue
            files = sorted(base.rglob("index.html"), key=lambda p: (len(p.relative_to(PUB).parts), str(p)))
            for fp in files:
                url = SITE + "/" + str(fp.parent.relative_to(PUB)).replace("\\", "/") + "/"
                if fp.parent == PUB / "embed" or True:
                    pass
                L.append(f"- {title_of(fp)}: {url}" + (f" — {desc_of(fp)}" if desc_of(fp) else ""))
        L.append("")
    L += ["## Cities covered by digital billboard guides", "", ", ".join(c[1] for c in ad.CITIES) + ".", ""]
    (PUB / "llms-full.txt").write_text("\n".join(L), encoding="utf-8")
    return len(L)


CSS = """
/* 100x growth engine */
.x-preview canvas { width: 100%; height: auto; display: block; border-radius: 14px; border: 1px solid var(--line); background: #1a1422; }
.x-preview { min-width: 0; }
.x-mock input[type="file"] { font-size: 14px; padding: 8px; max-width: 100%; }
.x-mock input[type="color"] { padding: 4px; height: 46px; cursor: pointer; }
.x-mock input[type="range"] { padding: 0; accent-color: #8e2fe3; min-height: 44px; }
.x-embed-grid { display: grid; grid-template-columns: minmax(0, 420px) minmax(0, 1fr); gap: 18px; align-items: start; }
.x-embed-frame { width: 100%; max-width: 420px; border: 1px solid var(--line); border-radius: 14px; background: #fff; display: block; }
.x-code, .x-tpl-text { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
.x-code { width: 100%; font-size: 13px; padding: 10px; border: 1.5px solid var(--line); border-radius: 10px; resize: vertical; box-sizing: border-box; }
.x-code-label { display: block; font-weight: 600; font-size: 15px; margin-bottom: 6px; }
.x-tpl-fields { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.x-tpl-text { white-space: pre-wrap; overflow-wrap: anywhere; font-size: 14px; line-height: 1.55; background: #fff; border: 1.5px solid var(--line); border-radius: 14px; padding: 18px 20px; margin: 0 0 24px; }
@media (max-width: 760px) {
  .x-embed-grid, .x-tpl-fields { grid-template-columns: minmax(0, 1fr); }
}
@media print {
  body:has(.x-tpl-out) .header, body:has(.x-tpl-out) .footer, body:has(.x-tpl-out) .post-head, body:has(.x-tpl-out) .lp-def,
  body:has(.x-tpl-out) .article-body, body:has(.x-tpl-out) .lp-faqs, body:has(.x-tpl-out) .article-cta, body:has(.x-tpl-out) .lp-links,
  body:has(.x-tpl-out) .x-tpl { display: none !important; }
  body:has(.x-tpl-out) main { padding: 0; margin: 0; max-width: none; }
  .x-tpl-text { border: none; padding: 0; font-size: 12pt; }
}
"""


def css():
    f = PUB / "tools.css"
    s = f.read_text(encoding="utf-8")
    if "/* 100x growth engine */" in s:
        s = s[:s.index("\n/* 100x growth engine */")] + "\n"
    f.write_text(s.rstrip() + "\n" + CSS, encoding="utf-8")


def main():
    base_names = bt.names
    known = dict(base_names())
    for q in bg.all_growth_pages() + ad.all_pages():
        known[q["path"]] = q["name"]
    pages = [mockup_page(), embed_hub(), templates_hub()] + [template_page(t) for t in T.TEMPLATES]
    pages += [compare_page(c) for c in C.COMPARES]
    pages += [industries_hub()] + [industry_page(i) for i in C.INDUSTRIES]
    known.update({p["path"]: p["name"] for p in pages})
    known.update({"/compare/": "Comparisons", "/tools/": "Free tools", FA: "For agencies", CBS: "Creator billboard slots",
                  "/digital-billboards/": "Digital billboards", "/digital-billboards/cost/": "Digital billboard cost"})
    bt.names = lambda: dict(known)
    city_pages = rebuild_cities()
    for p in pages:
        if len(p["title"]) > 60:
            print("long title", len(p["title"]), p["path"], p["title"])
        if len(p["desc"]) > 165:
            print("long desc", len(p["desc"]), p["path"])
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(bt.render(p), encoding="utf-8")
    for path, doc in embed_pages():
        d = PUB / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(doc, encoding="utf-8")
    css()
    expand_compare_hub()
    print("pages written:", len(pages) + 3, "+ city pages rebuilt:", len(city_pages))
    print("tools hub updated:", tools_hub())
    print("footers normalized:", normalize_footers())
    print("links wired:", add_links())
    llms(pages)
    all_paths = [p["path"] for p in pages] + [p for p, _ in embed_pages()] + [p["path"] for p in city_pages]
    print("sitemap urls:", sitemap(all_paths))
    print("llms-full lines:", llms_full())


if __name__ == "__main__":
    main()
    import build_ux  # unified UX shell: header, mobile menu, 4-column footer, conversion strips
    build_ux.main()
