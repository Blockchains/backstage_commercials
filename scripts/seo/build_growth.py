#!/usr/bin/env python3
"""Build the Billboard Slots sponsorship rate benchmark hub (/rates/), niche x platform benchmark pages,
the brand sponsor directory (/sponsors/) and its platform/category pages. Adds footer and homepage links,
updates sitemap.xml and llms.txt. Reuses the page template from scripts/seo/build_traffic.py.
Idempotent: safe to run repeatedly. Run after scripts/seo/build_traffic.py."""
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_traffic as bt  # noqa: E402

ROOT = bt.ROOT
PUB = bt.PUB
SITE = bt.SITE
DATE = "2026-12-21"
e = html.escape
A = bt.A
table = bt.table

LABEL = "Illustrative creator-market planning ranges (not cited studies)"

# ------------------------------------------------------------------ platforms and niches
PLATFORMS = {
    "youtube": dict(name="YouTube", label="YouTube", unit="video", units="videos", audience="subscribers", views="average views per video",
                    dedicated="Dedicated video", integrated="Integrated mention (60–90 seconds)",
                    formats=["Video Integration", "Background Placement", "Short-Form"],
                    deliver=[("Dedicated video", "A full video built around the sponsor's product, usually with a clear call to action and link."),
                             ("Integrated mention", "A 60–90 second segment inside a regular video, often near the start or middle."),
                             ("Background placement", "The sponsor's product or logo placed in your set (desk, shelf, wall frame or monitor) across one or more videos."),
                             ("Shorts add-on", "A short vertical cut that reuses the integration, posted as a YouTube Short.")],
                    tips=["Quote long-form videos and Shorts separately, because view patterns differ.",
                          "State how long the integration stays in the video and whether it is pinned in the description.",
                          "Price paid usage (the brand running your video as an ad) and category exclusivity as separate line items.",
                          "Share average views over your last 10 videos rather than your best video."]),
    "tiktok": dict(name="TikTok", label="TikTok", unit="video", units="videos", audience="followers", views="average views per video",
                   dedicated="Dedicated video", integrated="Integrated mention or product feature",
                   formats=["Short-Form", "Video Integration", "Background Placement"],
                   deliver=[("Dedicated video", "A short vertical video built around the sponsor's product or offer."),
                            ("Integrated feature", "The product featured naturally inside a regular video, such as a routine, review or skit."),
                            ("Background placement", "The product visible in the background of your usual filming setup."),
                            ("Series bundle", "Several videos over a set period, sometimes with a Spark Ads usage permission.")],
                   tips=["Agree whether the brand may boost your video with paid promotion, and for how long.",
                         "Confirm video length, hook style and whether the brand must approve the script.",
                         "Quote usage on the brand's own channels separately from posting on yours.",
                         "Offer a bundle of videos when a single post is unlikely to show results."]),
    "instagram": dict(name="Instagram", label="Instagram Reels", unit="Reel", units="Reels", audience="followers", views="average views per Reel",
                      dedicated="Dedicated Reel", integrated="Integrated mention or product feature",
                      formats=["Short-Form", "Video Integration", "Background Placement"],
                      deliver=[("Dedicated Reel", "A Reel built around the sponsor's product, with disclosure and a call to action."),
                               ("Integrated feature", "The product featured inside a regular Reel, such as a tutorial or day-in-the-life."),
                               ("Background placement", "The product visible in the background of your usual setup."),
                               ("Story frames add-on", "A few Story frames with a link sticker pointing to the brand.")],
                      tips=["List exactly what is included: Reel, Story frames, carousel or a Collab post.",
                            "Agree whether the brand can run the Reel as a partnership ad.",
                            "Confirm how long the content stays live and whether it can be reused.",
                            "Use average Reel views rather than follower count when you explain your price."]),
    "podcast": dict(name="Podcasts", label="Podcast", unit="episode", units="episodes", audience="listeners", views="average downloads or views per episode",
                    dedicated="Dedicated sponsored episode or segment", integrated="Host-read mention (pre-roll, mid-roll or post-roll)",
                    formats=["Podcast Read", "Background Placement", "Video Integration"],
                    deliver=[("Host-read mid-roll", "A host-read ad inside the episode, usually the most prominent slot."),
                             ("Pre-roll or post-roll", "A shorter host-read at the start or end of the episode."),
                             ("Background placement", "The sponsor's product or logo visible in the video podcast set behind the hosts."),
                             ("Episode bundle", "Several episodes over a month or season, sometimes with show notes links.")],
                    tips=["Say whether reads are host-read or pre-produced, and how long each read is.",
                          "Quote per episode or per thousand downloads, and state which you are using.",
                          "Include show notes links, timestamps and clips if you offer them.",
                          "For video podcasts, offer a background slot in the set as an add-on."]),
    "twitch": dict(name="Twitch", label="Twitch", unit="stream", units="streams", audience="followers", views="average concurrent viewers",
                   dedicated="Dedicated sponsored stream or segment", integrated="Integrated mention or shout-out",
                   formats=["Video Integration", "Background Placement", "Short-Form"],
                   deliver=[("Sponsored segment", "A planned segment during a stream, such as a demo, challenge or giveaway."),
                            ("Shout-out or mention", "A short spoken mention with a panel or chat command link."),
                            ("Background placement", "The sponsor's product, logo or artwork visible in your stream background for the agreed hours."),
                            ("Clips bundle", "Highlights and clips posted after the stream that carry the same placement.")],
                   tips=["Quote by stream hours or by month, and state your average concurrent viewers.",
                         "Agree how many mentions or segments are included per stream.",
                         "Include panels, chat commands and clips in the package if you offer them.",
                         "Keep category exclusivity clear, for example one drink or peripheral brand at a time."]),
    "newsletter": dict(name="Newsletters", label="Newsletter", unit="issue", units="issues", audience="subscribers", views="average opens per issue",
                       dedicated="Dedicated sponsored issue", integrated="Sponsored section or classified mention",
                       formats=["Newsletter", "Background Placement"],
                       deliver=[("Primary sponsorship", "The main sponsored section of an issue, usually near the top."),
                                ("Secondary placement or classified", "A shorter mention lower in the issue."),
                                ("Dedicated issue", "A whole issue written around the sponsor's topic or product."),
                                ("Multi-issue bundle", "Several issues over a month, sometimes with a background banner placement in the header.")],
                       tips=["Quote per issue or per thousand opens, and state which you use.",
                             "Share open rate and click rate from your own reports.",
                             "Agree placement position, word count, links and whether the sponsor copy is written by you or the brand.",
                             "Offer a multi-issue bundle for sponsors who want repeated exposure."]),
}

NICHES = {
    "tech": dict(name="Tech", adj="tech", brands="software, gadget, accessory and app brands",
                 note="Tech audiences often research purchases carefully, so demos, comparisons and honest pros and cons tend to suit sponsor integrations.",
                 niche_page="/niches/tech-youtubers/", vertical="/verticals/tech/"),
    "finance": dict(name="Finance", adj="finance", brands="banking, investing, budgeting and fintech brands",
                    note="Finance content carries extra responsibility: avoid promising returns, keep claims accurate and check whether the sponsor's product needs specific risk wording.",
                    niche_page="/niches/finance-creators/", vertical=None),
    "gaming": dict(name="Gaming", adj="gaming", brands="game publishers, peripheral, chair, snack and energy drink brands",
                   note="Gaming sponsorships often line up with game launches, sales events and new hardware, so dates and exclusivity windows matter.",
                   niche_page="/niches/gaming-streamers/", vertical="/verticals/gaming/"),
    "fitness": dict(name="Fitness", adj="fitness", brands="apparel, equipment, supplement and wellness brands",
                    note="Fitness integrations work best when the product is used in a real workout or routine rather than only shown.",
                    niche_page="/niches/fitness-creators/", vertical="/verticals/fitness/"),
    "beauty": dict(name="Beauty", adj="beauty", brands="skincare, cosmetics, haircare and fragrance brands",
                   note="Beauty audiences look for demonstrations on real skin and hair, and honest notes on results over time.",
                   niche_page=None, vertical="/verticals/beauty/"),
    "travel": dict(name="Travel", adj="travel", brands="booking, luggage, connectivity and tourism brands",
                   note="Travel sponsorships are often tied to a trip or season, so plan deliverables around filming dates and locations.",
                   niche_page=None, vertical=None),
    "cooking": dict(name="Cooking", adj="cooking", brands="meal kit, grocery, appliance and ingredient brands",
                    note="Cooking integrations usually show the product being used in a recipe, which gives sponsors a natural demonstration.",
                    niche_page="/niches/cooking-creators/", vertical="/verticals/food/"),
    "food": dict(name="Food", adj="food", brands="snack, drink, restaurant and grocery brands",
                 note="Food content is visual and fast, so clear product shots and a short, natural mention usually fit better than long scripts.",
                 niche_page="/niches/cooking-creators/", vertical="/verticals/food/"),
    "education": dict(name="Education", adj="education", brands="learning apps, course platforms and stationery or device brands",
                      note="Education audiences value usefulness, so sponsor messages that add a resource or tool tend to be better received.",
                      niche_page=None, vertical=None),
    "automotive": dict(name="Automotive", adj="automotive", brands="car, accessory, tool and insurance brands",
                       note="Automotive videos often feature long shots of vehicles and workshops, which gives background placements plenty of screen time.",
                       niche_page=None, vertical=None),
    "lifestyle": dict(name="Lifestyle", adj="lifestyle", brands="home, fashion, wellness and everyday consumer brands",
                      note="Lifestyle content covers daily routines, so sponsors can fit into several recurring formats.",
                      niche_page=None, vertical=None),
    "fashion": dict(name="Fashion", adj="fashion", brands="clothing, accessories, footwear and retail brands",
                    note="Fashion integrations often include try-ons and outfit styling, and brands may ask for usage rights for their own channels.",
                    niche_page=None, vertical=None),
    "business": dict(name="Business", adj="business", brands="software, finance, hiring and professional service brands",
                     note="Business audiences often include founders and professionals, which suits software and service sponsors.",
                     niche_page=None, vertical=None),
    "health": dict(name="Health", adj="health", brands="wellness, nutrition, fitness and health service brands",
                   note="Health topics need careful wording: avoid medical claims and follow the rules that apply to health advertising in your country.",
                   niche_page=None, vertical=None),
    "comedy": dict(name="Comedy", adj="comedy", brands="entertainment, snack, drink and app brands",
                   note="Comedy audiences notice forced ads quickly, so integrations written in your own comedic voice usually work best.",
                   niche_page=None, vertical=None),
    "true-crime": dict(name="True crime", adj="true crime", brands="entertainment, security, privacy and subscription brands",
                       note="True crime sponsorships should be handled sensitively; agree with the sponsor where ads sit so they do not clash with the story.",
                       niche_page=None, vertical=None),
    "irl": dict(name="IRL", adj="IRL and just chatting", brands="drink, snack, apparel and app brands",
                note="IRL streams move between locations, so agree which placements work on the go and which stay in the home setup.",
                niche_page=None, vertical=None),
    "marketing": dict(name="Marketing", adj="marketing", brands="marketing software, agency and productivity brands",
                      note="Marketing readers often evaluate tools for work, so sponsors benefit from practical examples and use cases.",
                      niche_page=None, vertical=None),
    "ai": dict(name="AI", adj="AI", brands="AI tools, developer platforms and productivity brands",
               note="AI audiences follow new tools closely, so sponsors often want timely placements around launches and updates.",
               niche_page=None, vertical=None),
}

# Illustrative planning CPM ranges (USD per 1,000 views/downloads/opens), by platform. Not cited studies.
BASE_CPM = {"youtube": (12, 30), "tiktok": (5, 15), "instagram": (6, 18), "podcast": (18, 40), "twitch": (4, 12), "newsletter": (15, 45)}
NICHE_FACTOR = {"tech": 1.2, "finance": 1.4, "business": 1.3, "marketing": 1.25, "ai": 1.3, "education": 1.0, "automotive": 1.1,
                "health": 1.05, "fitness": 1.0, "travel": 0.95, "beauty": 0.95, "cooking": 0.9, "food": 0.85, "fashion": 0.9,
                "lifestyle": 0.85, "true-crime": 0.9, "gaming": 0.8, "comedy": 0.75, "irl": 0.75}
TIERS = [("Nano", "1K–10K", 5000), ("Micro", "10K–50K", 25000), ("Mid", "50K–250K", 120000), ("Macro", "250K–1M", 500000)]

PAGES = [
    ("youtube", "tech"), ("youtube", "finance"), ("youtube", "gaming"), ("youtube", "fitness"), ("youtube", "beauty"),
    ("youtube", "travel"), ("youtube", "cooking"), ("youtube", "education"), ("youtube", "automotive"), ("youtube", "lifestyle"),
    ("tiktok", "beauty"), ("tiktok", "fashion"), ("tiktok", "tech"), ("tiktok", "fitness"), ("tiktok", "food"), ("tiktok", "gaming"),
    ("instagram", "fashion"), ("instagram", "beauty"), ("instagram", "fitness"), ("instagram", "travel"), ("instagram", "tech"), ("instagram", "food"),
    ("podcast", "tech"), ("podcast", "business"), ("podcast", "finance"), ("podcast", "health"), ("podcast", "comedy"), ("podcast", "true-crime"),
    ("twitch", "gaming"), ("twitch", "tech"), ("twitch", "irl"),
    ("newsletter", "tech"), ("newsletter", "finance"), ("newsletter", "marketing"), ("newsletter", "ai"), ("newsletter", "business"),
]


def slug(p, n):
    if p == "instagram":
        return f"instagram-reels-{n}-rates"
    if p == "podcast":
        return f"podcast-{n}-cpm-rates"
    return f"{p}-{n}-sponsorship-rates"


def money(x):
    if x >= 1000:
        return "$" + format(int(round(x, -2)), ",")
    if x >= 100:
        return "$" + str(int(round(x, -1)))
    return "$" + str(int(round(x)))


def cpm_range(p, n):
    lo, hi = BASE_CPM[p]
    f = NICHE_FACTOR[n]
    return lo * f, hi * f


def rates_rows(p, n):
    lo, hi = cpm_range(p, n)
    rows = []
    for tier, size, views in TIERS:
        d_lo, d_hi = views / 1000 * lo, views / 1000 * hi
        rows.append([f"{tier} ({size} {PLATFORMS[p]['audience']})",
                     f"{money(d_lo)}–{money(d_hi)}",
                     f"{money(d_lo * .4)}–{money(d_hi * .6)}",
                     f"{money(d_lo * .15)}–{money(d_hi * .3)}",
                     f"{money(d_lo * 1.3)}–{money(d_hi * 1.6)}"])
    return rows


def page_title(p, n):
    P, N = PLATFORMS[p], NICHES[n]
    if p == "instagram":
        return f"Instagram Reels {N["name"]} Sponsorship Rates"
    if p == "podcast":
        return f"{N["name"]} Podcast CPM and Sponsorship Rates"
    if p == "newsletter":
        return f"{N["name"]} Newsletter Sponsorship Rates"
    return f"{P["name"]} {N["name"]} Sponsorship Rates"


def h1_for(p, n):
    P, N = PLATFORMS[p], NICHES[n]
    if p == "instagram":
        return f"Instagram Reels {N["adj"]} sponsorship rates"
    if p == "podcast":
        return f"{N["name"]} podcast CPM and sponsorship rates"
    return f"{P["name"]} {N["adj"]} sponsorship rates"



# ------------------------------------------------------------------ rate pages
QUICK_CALC_JS = r"""
        <script>
        (function () {
          var box = document.getElementById('rq');
          if (!box) return;
          var views = document.getElementById('rq-views'), cpm = document.getElementById('rq-cpm'), msg = document.getElementById('rq-msg');
          var fmt = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
          function set(id, v) { document.getElementById(id).textContent = v === null ? '–' : fmt.format(v); }
          function calc() {
            var a = views.value.trim(), b = cpm.value.trim();
            var v = a === '' ? null : Number(a), c = b === '' ? null : Number(b);
            if ((v !== null && (!isFinite(v) || v < 0)) || (c !== null && (!isFinite(c) || c < 0))) { msg.textContent = 'Please enter positive numbers only.'; v = null; }
            else if (v === null || c === null) { msg.textContent = 'Enter your ' + box.getAttribute('data-views') + ' and a CPM assumption to see estimates.'; }
            else { msg.textContent = ''; }
            var d = (v === null || c === null || msg.textContent.indexOf('positive') >= 0) ? null : v / 1000 * c;
            set('rq-ded', d); set('rq-int', d === null ? null : d * 0.5); set('rq-bg', d === null ? null : d * 0.25); set('rq-bun', d === null ? null : d * 1.45);
          }
          views.addEventListener('input', calc); cpm.addEventListener('input', calc);
          calc();
        })();
        </script>
"""


def quick_calc(p, n):
    P, N = PLATFORMS[p], NICHES[n]
    full = f"/tools/sponsorship-calculator/?platform={p}&amp;niche={n}"
    lo, hi = cpm_range(p, n)
    return f"""        <section class="lp-calc rq" id="rq" data-views="{e(P['views'])}" aria-labelledby="rq-h">
          <h2 id="rq-h">Quick {e(P["label"])} {e(N["adj"])} sponsorship calculator</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields">
              <label>{e(P['views'][0].upper() + P['views'][1:])}
                <input id="rq-views" type="number" inputmode="numeric" min="0" step="any" placeholder="e.g. 20000" />
              </label>
              <label>CPM assumption (USD per 1,000)
                <input id="rq-cpm" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. {int(round((lo + hi) / 2))}" />
              </label>
              <p class="tg-note">The placeholder shows the middle of the illustrative planning range on this page (${int(round(lo))}–${int(round(hi))}). Enter your own assumption.</p>
              <div class="tg-actions">
                <a class="tg-btn" href="{full}">Open full calculator for {e(P["label"])} {e(N["adj"])}</a>
              </div>
            </div>
            <div class="lp-out" aria-live="polite">
              <dl>
                <div><dt>{e(P['dedicated'])}</dt><dd id="rq-ded">–</dd></div>
                <div><dt>{e(P['integrated'])} (about 50%)</dt><dd id="rq-int">–</dd></div>
                <div><dt>Background placement via Billboard Slots (about 25%)</dt><dd id="rq-bg">–</dd></div>
                <div class="lp-total"><dt>Bundle (about 145%)</dt><dd id="rq-bun">–</dd></div>
              </dl>
              <p class="lp-msg" id="rq-msg"></p>
              <p class="tg-note">Calculated only from the numbers you enter. The percentages are editable planning assumptions, not market rates.</p>
            </div>
          </div>
        </section>
{QUICK_CALC_JS}"""


def rate_page(p, n, all_slugs):
    P, N = PLATFORMS[p], NICHES[n]
    s = slug(p, n)
    path = f"/rates/{s}/"
    title = page_title(p, n)
    assert len(title) <= 60, title
    lo, hi = cpm_range(p, n)
    unit = P["unit"]
    desc = f"Illustrative {P["label"]} {N["adj"]} sponsorship rates by audience tier and format, with a quick calculator, negotiation checklist and deliverables guide."
    if len(desc) > 160:
        desc = f"Illustrative {P["label"]} {N["adj"]} sponsorship rates by tier and format, with a quick calculator, negotiation checklist and deliverables guide."
    rows = rates_rows(p, n)
    same_platform = [(slug(a, b), a, b) for a, b in PAGES if a == p and b != n]
    same_niche = [(slug(a, b), a, b) for a, b in PAGES if b == n and a != p]
    related_rates = (same_platform[:3] + same_niche[:2])
    faq = [
        (f"How much do {P["label"]} {N["adj"]} sponsorships pay?",
         f"There is no single rate. As an illustrative planning range, a dedicated {P["label"]} {N["adj"]} {unit} works out at roughly ${int(round(lo))}–${int(round(hi))} per 1,000 {P['views'].replace('average ', '').split(' per ')[0]}, multiplied by your typical reach. These are planning ranges, not cited studies, so adjust them with your own analytics and past deals."),
        (f"How is a background placement priced compared with a dedicated {unit}?",
         f"On this page a background placement via Billboard Slots is planned at about 15–30% of a dedicated {unit}, because it sits in the scene rather than taking over the content. Creators often sell background slots as a recurring package across several {P['units']}."),
        ("Are these rates guaranteed?",
         "No. They are illustrative creator-market planning ranges to help you start a conversation. Your actual fee depends on your audience, engagement, deliverables, usage rights and exclusivity."),
        (f"What should a {P["label"]} {N["adj"]} sponsorship deliverables list include?",
         f"List each format ({P['dedicated'].lower()}, integrated mentions, background placements), how many {P['units']}, deadlines, approval rounds, disclosure, usage rights and exclusivity."),
        ("How do I pitch a brand with these rates?",
         "Build a media kit, prepare a placed example of the brand in your content with Billboard Slots, and send a short pitch with your proposed package and rate range."),
    ]
    sections = []
    sections.append((f"Illustrative {P["label"]} {N["adj"]} rate table by audience tier",
                     f'<p class="rq-label"><strong>{e(LABEL)}.</strong> Figures are in USD per {e(unit)} and assume typical reach at the middle of each tier. Scale them to your own {e(P["views"])} with the calculator above.</p>'
                     + table(["Audience tier", P["dedicated"], P["integrated"], "Background placement via Billboard Slots", "Bundle"], rows)
                     + f"<p>{e(N['note'])} Brands that often sponsor {e(N["adj"])} creators include {e(N["brands"])}; see the {A('/sponsors/', 'brand sponsor directory')}.</p>"))
    checklist = P["tips"] + [
        f"Explain why your {N["adj"]} audience fits the sponsor, using audience region and interests from your own analytics.",
        "Put deliverables, deadlines, revision rounds, payment terms and disclosure in writing before you start.",
        "Ask whether the brand wants usage rights or exclusivity, and price those separately.",
    ]
    sections.append((f"Negotiation checklist for {P["label"]} {N["adj"]} creators",
                     "<ul>" + "".join(f"<li>{e(x)}</li>" for x in checklist) + "</ul>"))
    sections.append((f"{P["label"]} deliverables guide",
                     table(["Deliverable", "What it usually includes"], [[a, b] for a, b in P["deliver"]])
                     + f"<p>Prepare a placed example before you pitch: Billboard Slots places the brand's product into a{"n" if unit[0] in "aeiou" else ""} {e(unit)} you already made, so the sponsor can see how it would look. Then build your {A('/tools/media-kit-generator/', 'media kit card')} and draft outreach with the {A('/tools/pitch-email-generator/', 'pitch email generator')}.</p>"))
    links = []
    for rs, a, b in related_rates:
        links.append(f'<li><a href="/rates/{rs}/">{e(page_title(a, b))}</a></li>')
    links.append(f'<li>{A("/rates/", "All sponsorship rate benchmarks")}</li>')
    if N["niche_page"]:
        links.append(f'<li>{A(N["niche_page"], "Background billboard slots for " + N["name"].lower() + " creators")}</li>')
    links.append(f'<li>{A("/niches/", "Creator niche guides")}</li>')
    if N["vertical"]:
        links.append(f'<li>{A(N["vertical"], N["name"] + " product placement ideas")}</li>')
    links.append(f'<li>{A("/sponsors/", "Brand sponsor directory")}</li>')
    links.append(f'<li>{A("/tools/sponsorship-calculator/", "Sponsorship calculator")}</li>')
    links.append(f'<li>{A("/tools/media-kit-generator/", "Media kit generator")}</li>')
    links.append(f'<li>{A("/compare/", "Sponsorship comparisons")}</li>')
    sections.append(("Related rates, niches and tools", '<ul class="rq-links">' + "".join(links) + "</ul>"))
    return dict(path=path, name=title, chip="Rate benchmark", kind="rate", parent=("/rates/", "Sponsorship rates"),
                title=title, desc=desc, h1=h1_for(p, n),
                deck=f"Plan your {P["label"]} {N["adj"]} sponsorship fees by audience tier and format, then calculate a range from your own numbers.",
                definition=f"{P["label"]} {N["adj"]} sponsorship rates are the fees creators charge brands for sponsored {P['units']}, integrated mentions, background placements and bundles. The ranges on this page are illustrative planning ranges, not cited studies.",
                sections=sections, body=None, faq=faq, related=[], platform=p, niche=n, slug=s)


def rates_hub(rate_pages):
    groups = []
    for p in PLATFORMS:
        items = [rp for rp in rate_pages if rp["platform"] == p]
        groups.append((p, items))
    pills = ['<div class="sp-filters" id="rh-filters" aria-label="Filter benchmarks">',
             '<div class="sp-filter-row"><span class="sp-filter-label">Platform</span><button type="button" class="sp-pill is-on" data-filter="platform" data-value="">All</button>'
             + "".join(f'<button type="button" class="sp-pill" data-filter="platform" data-value="{p}">{e(PLATFORMS[p]["label"])}</button>' for p in PLATFORMS) + "</div>",
             '<div class="sp-filter-row"><span class="sp-filter-label">Niche</span><button type="button" class="sp-pill is-on" data-filter="niche" data-value="">All</button>'
             + "".join(f'<button type="button" class="sp-pill" data-filter="niche" data-value="{n}">{e(NICHES[n]["name"])}</button>' for n in dict.fromkeys(b for _, b in PAGES)) + "</div>",
             "</div>"]
    cards = []
    for p, items in groups:
        cards.append(f'          <section class="rh-group" data-group="{p}" aria-labelledby="rh-{p}"><h2 id="rh-{p}">{e(PLATFORMS[p]["label"])} sponsorship rates</h2><div class="tg-hub-tools">')
        for rp in items:
            cards.append(f'            <a class="tg-tool-card rh-card" data-platform="{p}" data-niche="{rp["niche"]}" href="{rp["path"]}"><strong>{e(rp["title"])}</strong><span>{e(PLATFORMS[p]["label"])} · {e(NICHES[rp["niche"]]["name"])}</span><em>Open →</em></a>')
        cards.append("          </div></section>")
    js = """        <script>
        (function () {
          var state = { platform: '', niche: '' };
          var pills = document.querySelectorAll('#rh-filters .sp-pill');
          function apply() {
            document.querySelectorAll('.rh-card').forEach(function (c) {
              var ok = (!state.platform || c.getAttribute('data-platform') === state.platform) && (!state.niche || c.getAttribute('data-niche') === state.niche);
              c.hidden = !ok;
            });
            document.querySelectorAll('.rh-group').forEach(function (g) { g.hidden = !g.querySelector('.rh-card:not([hidden])'); });
          }
          pills.forEach(function (b) {
            b.addEventListener('click', function () {
              var f = b.getAttribute('data-filter'); state[f] = b.getAttribute('data-value');
              pills.forEach(function (o) { if (o.getAttribute('data-filter') === f) o.classList.toggle('is-on', o === b); });
              apply();
            });
          });
        })();
        </script>
"""
    body = "        " + "\n        ".join(pills) + "\n" + f'        <p class="rq-label"><strong>{e(LABEL)}.</strong> Each benchmark page lists planning ranges by audience tier and format, with a quick calculator.</p>\n' + "\n".join(cards) + "\n" + js
    return dict(path="/rates/", name="Sponsorship rates", chip="Rate benchmarks", kind="ratehub",
                title="Creator Sponsorship Rates and CPM Benchmarks by Niche",
                desc="Sponsorship rate and CPM benchmarks for YouTube, TikTok, Instagram Reels, podcast, Twitch and newsletter creators, by niche, with quick calculators.",
                h1="Creator sponsorship rates and CPM benchmarks",
                deck=f"{len(rate_pages)} benchmark pages for YouTube, TikTok, Instagram Reels, podcasts, Twitch and newsletters, grouped by niche.",
                definition="A sponsorship rate benchmark is a planning range for what creators charge brands for sponsored content, grouped by platform, niche, audience size and format.",
                sections=[("How to use these benchmarks",
                           "<p>Pick your platform and niche, find your audience tier, and compare dedicated, integrated, background and bundle formats. Then enter your own views and CPM assumption in the quick calculator on each page, or open the "
                           + A("/tools/sponsorship-calculator/", "sponsorship calculator") + " to compare sponsor segments with recurring background billboard slots.</p>"
                           "<p>When you have a range, present it with your " + A("/tools/media-kit-generator/", "media kit") + ", find brands in the " + A("/sponsors/", "brand sponsor directory")
                           + " and draft outreach with the " + A("/tools/pitch-email-generator/", "pitch email generator") + ".</p>")],
                body=body, faq=[
                    ("What is a CPM in creator sponsorships?", "CPM means cost per mille, the price per 1,000 views, downloads or opens. Many creators use a CPM assumption multiplied by their typical reach to plan a fee."),
                    ("Are the benchmark rates on these pages from a study?", "No. They are illustrative creator-market planning ranges, not cited studies. Use your own analytics and past deals to set your final price."),
                    ("Which platforms are covered?", "YouTube, TikTok, Instagram Reels, podcasts, Twitch and newsletters."),
                    ("How do background placements compare with dedicated sponsorships?", "Background placements sit in the scene of your content, so creators often plan them at a lower share of a dedicated sponsorship and sell them as recurring packages."),
                ],
                related=["/tools/sponsorship-calculator/", "/sponsors/", "/tools/", "/niches/", "/compare/"])



# ------------------------------------------------------------------ sponsors
CATS = [("tech", "Tech"), ("saas", "SaaS"), ("productivity", "Productivity"), ("gaming", "Gaming"), ("finance", "Finance"),
        ("fitness", "Fitness & wellness"), ("beauty", "Beauty & fashion"), ("food", "Food & drink"), ("travel", "Travel")]
SPLATS = [("youtube", "YouTube"), ("tiktok", "TikTok"), ("instagram", "Instagram"), ("podcast", "Podcasts"), ("twitch", "Twitch"), ("newsletter", "Newsletters")]
FMTS = [("integration", "Video Integration"), ("background", "Background Placement"), ("podcast", "Podcast Read"), ("newsletter", "Newsletter"), ("short", "Short-Form")]

# name, url, category, platforms, formats, pitch tip. Public, well-known brands; no contact details or budgets.
BRANDS = [
    ("NordVPN", "https://nordvpn.com/", "tech", ["youtube", "podcast", "twitch"], ["integration", "podcast", "background"], "Lead with a short demo of online privacy or public Wi-Fi safety that fits your usual content."),
    ("Surfshark", "https://surfshark.com/", "tech", ["youtube", "podcast"], ["integration", "podcast"], "Show a practical privacy or streaming use case your audience already cares about."),
    ("ExpressVPN", "https://www.expressvpn.com/", "tech", ["youtube", "podcast"], ["integration", "podcast"], "Pitch a clear, simple explanation of VPN benefits tied to a topic your viewers search for."),
    ("Squarespace", "https://www.squarespace.com/", "saas", ["youtube", "podcast", "instagram"], ["integration", "podcast", "background"], "Offer to build or show a simple website or portfolio page as part of the integration."),
    ("Wix", "https://www.wix.com/", "saas", ["youtube", "instagram", "tiktok"], ["integration", "short"], "Show how quickly a small business or creator site can be set up, using your own example."),
    ("Shopify", "https://www.shopify.com/", "saas", ["youtube", "podcast", "tiktok"], ["integration", "podcast", "short"], "Pitch to audiences interested in starting a business or selling products online."),
    ("Notion", "https://www.notion.com/", "productivity", ["youtube", "newsletter", "tiktok"], ["integration", "newsletter", "background"], "Share a real template or workflow you use, such as a content calendar or planning system."),
    ("Canva", "https://www.canva.com/", "productivity", ["youtube", "instagram", "tiktok"], ["integration", "short", "background"], "Show a design you made for your own channel, such as thumbnails or social posts."),
    ("Grammarly", "https://www.grammarly.com/", "productivity", ["youtube", "newsletter"], ["integration", "newsletter"], "Pitch writing, study or work audiences and show the tool used on real text."),
    ("Linear", "https://linear.app/", "productivity", ["youtube", "newsletter", "podcast"], ["integration", "newsletter", "podcast"], "Suitable for developer and product audiences; show a real project workflow."),
    ("Framer", "https://www.framer.com/", "saas", ["youtube", "newsletter", "instagram"], ["integration", "newsletter", "short"], "Show a landing page or portfolio built with the tool, ideally for your own brand."),
    ("Vercel", "https://vercel.com/", "tech", ["youtube", "newsletter", "podcast"], ["integration", "newsletter", "podcast"], "Best for developer audiences; pitch a build or deploy walkthrough."),
    ("Anthropic", "https://www.anthropic.com/", "tech", ["youtube", "podcast", "newsletter"], ["integration", "podcast", "newsletter"], "Pitch AI and tech audiences with a practical demonstration of an AI assistant in your workflow."),
    ("ElevenLabs", "https://elevenlabs.io/", "tech", ["youtube", "podcast", "tiktok"], ["integration", "podcast", "short"], "Demonstrate voice or audio features inside content where audio quality matters."),
    ("Skillshare", "https://www.skillshare.com/", "productivity", ["youtube", "instagram", "podcast"], ["integration", "podcast"], "Connect the sponsor to a skill your audience wants to learn, such as editing, design or business."),
    ("Brilliant", "https://brilliant.org/", "tech", ["youtube", "podcast"], ["integration", "podcast"], "Pitch education, science and tech audiences and show an interactive lesson."),
    ("Coursera", "https://www.coursera.org/", "productivity", ["youtube", "newsletter"], ["integration", "newsletter"], "Pitch career and education audiences with a course relevant to your niche."),
    ("Duolingo", "https://www.duolingo.com/", "productivity", ["tiktok", "instagram", "youtube"], ["short", "integration"], "Short, playful formats suit language-learning audiences across platforms."),
    ("Audible", "https://www.audible.com/", "tech", ["podcast", "youtube"], ["podcast", "integration"], "Podcast audiences are a natural fit; mention a title that matches your show's topic."),
    ("AG1", "https://drinkag1.com/", "fitness", ["podcast", "youtube", "instagram"], ["podcast", "integration", "background"], "Show the product in a morning or training routine, and keep health claims accurate."),
    ("Gymshark", "https://www.gymshark.com/", "fitness", ["instagram", "tiktok", "youtube"], ["short", "integration", "background"], "Show apparel in real workouts; fitness creators often share try-on or training content."),
    ("Oura", "https://ouraring.com/", "fitness", ["youtube", "instagram", "podcast"], ["integration", "podcast", "background"], "Pitch sleep, recovery and wellness content and show how you use the data."),
    ("Whoop", "https://www.whoop.com/", "fitness", ["instagram", "youtube", "podcast"], ["integration", "podcast", "background"], "Suitable for training and recovery content; show real usage during workouts."),
    ("Liquid I.V.", "https://www.liquid-iv.com/", "fitness", ["instagram", "tiktok", "youtube"], ["short", "integration", "background"], "Hydration fits workouts, travel and busy-day content; keep the product visible in the scene."),
    ("BetterHelp", "https://www.betterhelp.com/", "fitness", ["podcast", "youtube"], ["podcast", "integration"], "Handle mental health topics sensitively and follow platform and local advertising rules."),
    ("Manscaped", "https://www.manscaped.com/", "beauty", ["youtube", "podcast"], ["integration", "podcast", "background"], "Common on men's lifestyle, comedy and gaming channels; keep the tone consistent with your content."),
    ("Ridge", "https://ridge.com/", "beauty", ["youtube", "instagram", "tiktok"], ["integration", "short", "background"], "Everyday-carry and lifestyle content suits wallets and accessories shown in the scene."),
    ("Raycon", "https://www.rayconglobal.com/", "tech", ["youtube", "tiktok", "instagram"], ["integration", "short", "background"], "Show earbuds in daily use, such as workouts, commuting or editing."),
    ("Nike", "https://www.nike.com/", "fitness", ["instagram", "tiktok", "youtube"], ["short", "integration"], "Sports, fitness and streetwear creators can pitch training or styling content."),
    ("Sephora", "https://www.sephora.com/", "beauty", ["instagram", "tiktok", "youtube"], ["short", "integration"], "Beauty creators can pitch routines, hauls or tutorials featuring products available from the retailer."),
    ("Glossier", "https://www.glossier.com/", "beauty", ["instagram", "tiktok"], ["short", "integration", "background"], "Pitch natural, routine-based beauty content with the product visible in the scene."),
    ("CeraVe", "https://www.cerave.com/", "beauty", ["tiktok", "instagram", "youtube"], ["short", "integration"], "Skincare routine content suits cleansers and moisturisers; keep claims accurate."),
    ("Factor", "https://www.factor75.com/", "food", ["youtube", "podcast", "instagram"], ["integration", "podcast", "background"], "Show a meal being prepared or eaten in a busy-day routine."),
    ("HelloFresh", "https://www.hellofresh.com/", "food", ["youtube", "instagram", "podcast"], ["integration", "podcast", "background"], "Cooking creators can film a full recipe using the meal kit."),
    ("Asus ROG", "https://rog.asus.com/", "gaming", ["youtube", "twitch"], ["integration", "background"], "Gaming and tech setups suit hardware shown on the desk or in the background."),
    ("Logitech G", "https://www.logitechg.com/", "gaming", ["youtube", "twitch", "tiktok"], ["integration", "background", "short"], "Peripherals are naturally visible on gaming desks; offer a background slot in your setup."),
    ("Elgato", "https://www.elgato.com/", "gaming", ["twitch", "youtube"], ["integration", "background"], "Streaming gear such as lights, cameras and key lights fits streamer setups and tutorials."),
    ("Razer", "https://www.razer.com/", "gaming", ["twitch", "youtube", "tiktok"], ["integration", "background", "short"], "Gaming peripherals and accessories can sit in the background of streams and videos."),
    ("SteelSeries", "https://steelseries.com/", "gaming", ["twitch", "youtube"], ["integration", "background"], "Headsets, keyboards and mice are natural background products for gaming creators."),
    ("Corsair", "https://www.corsair.com/", "gaming", ["youtube", "twitch"], ["integration", "background"], "PC builds and desk setups give hardware brands long screen time in the background."),
    ("Wise", "https://wise.com/", "finance", ["youtube", "newsletter", "podcast"], ["integration", "newsletter", "podcast"], "Travel, expat and freelance audiences suit international money transfer content."),
    ("Revolut", "https://www.revolut.com/", "finance", ["youtube", "instagram", "tiktok"], ["integration", "short"], "Pitch budgeting, travel and everyday finance content; keep financial claims accurate."),
    ("Coinbase", "https://www.coinbase.com/", "finance", ["youtube", "podcast", "newsletter"], ["integration", "podcast", "newsletter"], "Crypto and finance audiences; include appropriate risk wording where required."),
    ("Robinhood", "https://robinhood.com/", "finance", ["youtube", "podcast", "newsletter"], ["integration", "podcast", "newsletter"], "Investing audiences; follow financial promotion rules in your country."),
    ("Booking.com", "https://www.booking.com/", "travel", ["youtube", "instagram", "tiktok"], ["integration", "short"], "Travel creators can tie the sponsor to a trip, destination guide or planning video."),
    ("Airalo", "https://www.airalo.com/", "travel", ["youtube", "instagram", "tiktok"], ["integration", "short", "background"], "Travel content suits eSIM connectivity; show setup before or during a trip."),
]

DISCLAIMER = "Demo &amp; reference directory. Brands shown are independent companies and are not affiliated with Billboard Slots."


def brand_cards():
    out = ['        <div class="sp-grid" id="sp-grid">']
    pl = dict(SPLATS); fm = dict(FMTS); ct = dict(CATS)
    for name, url, cat, plats, fmts, tip in BRANDS:
        host = re.sub(r"^https://(www\.)?", "", url).rstrip("/")
        out.append(f'''          <article class="sp-card" data-name="{e(name.lower())}" data-cat="{cat}" data-platforms="{" ".join(plats)}" data-formats="{" ".join(fmts)}">
            <h3>{e(name)}</h3>
            <p class="sp-cat">{e(ct[cat])}</p>
            <p class="sp-site"><a href="{url}" rel="noopener nofollow" target="_blank">{e(host)}</a></p>
            <p><strong>Platforms:</strong> {e(", ".join(pl[x] for x in plats))}</p>
            <p><strong>Formats:</strong> {e(", ".join(fm[x] for x in fmts))}</p>
            <p class="sp-tip"><strong>Pitch angle:</strong> {e(tip)}</p>
          </article>''')
    out.append("        </div>")
    return "\n".join(out)


SPONSOR_JS = """        <script>
        (function () {
          var q = document.getElementById('sp-q');
          if (!q) return;
          var state = { niche: '', platform: '', format: '' };
          var cards = [].slice.call(document.querySelectorAll('.sp-card'));
          var count = document.getElementById('sp-count');
          function apply() {
            var term = q.value.trim().toLowerCase(), shown = 0;
            cards.forEach(function (c) {
              var ok = (!term || c.textContent.toLowerCase().indexOf(term) >= 0)
                && (!state.niche || c.getAttribute('data-cat') === state.niche)
                && (!state.platform || c.getAttribute('data-platforms').split(' ').indexOf(state.platform) >= 0)
                && (!state.format || c.getAttribute('data-formats').split(' ').indexOf(state.format) >= 0);
              c.hidden = !ok; if (ok) shown++;
            });
            count.textContent = shown + (shown === 1 ? ' brand' : ' brands') + ' shown';
            document.getElementById('sp-empty').hidden = shown !== 0;
          }
          q.addEventListener('input', apply);
          document.querySelectorAll('.sp-filters .sp-pill').forEach(function (b) {
            b.addEventListener('click', function () {
              var f = b.getAttribute('data-filter'); state[f] = b.getAttribute('data-value');
              document.querySelectorAll('.sp-filters .sp-pill[data-filter="' + f + '"]').forEach(function (o) { o.classList.toggle('is-on', o === b); });
              apply();
            });
          });
          document.getElementById('sp-reset').addEventListener('click', function () {
            q.value = ''; state = { niche: '', platform: '', format: '' };
            document.querySelectorAll('.sp-filters .sp-pill').forEach(function (o) { o.classList.toggle('is-on', o.getAttribute('data-value') === ''); });
            apply();
          });
          var params = new URLSearchParams(location.search);
          ['niche', 'platform', 'format'].forEach(function (f) {
            var v = params.get(f); if (!v) return;
            var b = document.querySelector('.sp-filters .sp-pill[data-filter="' + f + '"][data-value="' + v.replace(/[^a-z]/g, '') + '"]');
            if (b) b.click();
          });
          apply();
        })();
        </script>
"""


def pill_row(label, key, pairs):
    return (f'<div class="sp-filter-row"><span class="sp-filter-label">{e(label)}</span><button type="button" class="sp-pill is-on" data-filter="{key}" data-value="">All</button>'
            + "".join(f'<button type="button" class="sp-pill" data-filter="{key}" data-value="{v}">{e(t)}</button>' for v, t in pairs) + "</div>")


def sponsor_tools_links():
    return ("<p>Next steps: draft outreach with the " + A("/tools/pitch-email-generator/", "pitch email generator") + ", build your "
            + A("/tools/media-kit-generator/", "media kit") + ", check planning ranges on " + A("/rates/", "sponsorship rate benchmarks")
            + " and estimate fees with the " + A("/tools/sponsorship-calculator/", "sponsorship calculator") + ".</p>")


def sponsors_hub():
    filters = ('        <div class="sp-search lp-fields tg-fields"><label for="sp-q">Search brands</label>'
               '<input id="sp-q" type="search" placeholder="e.g. VPN, gaming, Notion" autocomplete="off" /></div>\n'
               '        <div class="sp-filters" aria-label="Filter brands">\n          ' + pill_row("Niche", "niche", CATS)
               + "\n          " + pill_row("Platform", "platform", SPLATS) + "\n          " + pill_row("Placement format", "format", FMTS)
               + '\n        </div>\n        <p class="sp-count-row"><span id="sp-count" role="status"></span> <button type="button" class="lp-reset" id="sp-reset">Reset filters</button></p>\n')
    body = (f'        <p class="sp-disclaimer">{DISCLAIMER}</p>\n' + filters + brand_cards()
            + '\n        <p class="sp-empty" id="sp-empty" hidden>No brands match these filters. Try clearing the search or choosing All.</p>\n' + SPONSOR_JS)
    plat_links = "".join(f'<li><a href="/sponsors/{v if v != "podcast" else "podcasts"}/">Brands sponsoring creators on {e(t)}</a></li>' for v, t in SPLATS)
    cat_links = "".join(f'<li><a href="/sponsors/{v}/">{e(t)} brands that sponsor creators</a></li>' for v, t in CATS)
    sections = [
        ("How to use this directory",
         "<p>Search by brand name or keyword, then filter by niche, platform and placement format. Each card lists the brand's official website, the platforms where it commonly runs creator campaigns, typical placement formats and a pitch angle idea.</p>"
         "<p>Before pitching, check the brand's own website for its current creator or partnership programme, and use the brand's official contact channels. This directory does not list contact details.</p>"
         + sponsor_tools_links()),
        ("Browse by platform", '<ul class="rq-links">' + plat_links + "</ul>"),
        ("Browse by category", '<ul class="rq-links">' + cat_links + "</ul>"),
        ("Directory notice", f'<p class="sp-disclaimer">{DISCLAIMER}</p>'),
    ]
    return dict(path="/sponsors/", name="Sponsor directory", chip="Sponsor directory", kind="sponsorhub",
                title="Brand Sponsor Directory for Creators and Influencers",
                desc=f"Directory of {len(BRANDS)} well-known brands that sponsor creators, filterable by niche, platform and placement format, with pitch angle ideas.",
                h1="Brand sponsor directory for creators",
                deck="Find well-known brands that sponsor creators, filter by niche, platform and placement format, and plan your pitch.",
                definition="A brand sponsor directory lists companies known for creator sponsorships, with their category, platforms and placement formats, to help creators decide who to pitch.",
                sections=sections, body=body, faq=[
                    ("Which brands are listed in the directory?", f"The directory lists {len(BRANDS)} well-known public brands that sponsor creators across tech, SaaS, productivity, gaming, finance, fitness and wellness, beauty and fashion, food and drink, and travel."),
                    ("Are these brands affiliated with Billboard Slots?", "No. Brands shown are independent companies and are not affiliated with Billboard Slots."),
                    ("Does the directory include brand contact emails?", "No. Use each brand's official website and its official partnership channels to get in touch."),
                    ("How do I pitch a brand from the directory?", "Prepare a placed example of the brand's product in your content, build a media kit, and send a short pitch using the pitch email generator."),
                ], related=["/tools/pitch-email-generator/", "/tools/media-kit-generator/", "/rates/", "/tools/"])


PLAT_SLUG = {"youtube": "youtube", "tiktok": "tiktok", "instagram": "instagram", "podcast": "podcasts", "twitch": "twitch", "newsletter": "newsletters"}
PLAT_NOTES = {
    "youtube": "On YouTube, brands commonly sponsor dedicated videos, integrated mentions and background placements in a creator's set.",
    "tiktok": "On TikTok, brand campaigns often use short dedicated videos, product features inside trends or routines, and creator-led series.",
    "instagram": "On Instagram, brands commonly sponsor Reels, Story frames and Collab posts with creators.",
    "podcast": "On podcasts, brands commonly buy host-read pre-roll, mid-roll or post-roll spots, sometimes across several episodes.",
    "twitch": "On Twitch, brands commonly sponsor stream segments, shout-outs and background placements visible during streams.",
    "newsletter": "In newsletters, brands commonly sponsor a primary section, a classified mention or a dedicated issue.",
}


def sponsor_landing(kind, key):
    pl = dict(SPLATS); ct = dict(CATS); fm = dict(FMTS)
    if kind == "platform":
        items = [b for b in BRANDS if key in b[3]]
        s = PLAT_SLUG[key]
        label = pl[key]
        title = f"Brands Sponsoring Creators on {label}"
        h1 = f"Brands sponsoring creators on {label}"
        intro = PLAT_NOTES[key]
    else:
        items = [b for b in BRANDS if b[2] == key]
        s = key
        label = ct[key]
        title = f"{label} Brands That Sponsor Creators"
        h1 = f"{label} brands that sponsor creators"
        intro = f"{label} brands often work with creators whose audience matches their customers, through sponsored content, product placements and recurring packages."
    path = f"/sponsors/{s}/"
    rows = [[f'<a href="{b[1]}" rel="noopener nofollow" target="_blank">{e(b[0])}</a>', e(ct[b[2]]), e(", ".join(pl[x] for x in b[3])), e(", ".join(fm[x] for x in b[4]))] for b in items]
    tips = "".join(f"<li><strong>{e(b[0])}:</strong> {e(b[5])}</li>" for b in items)
    rate_links = ""
    if kind == "platform":
        rp = [f"/rates/{slug(p, n)}/" for p, n in PAGES if p == key]
        rate_links = "<p>Planning ranges: " + ", ".join(f'<a href="{r}">{e(r.split("/")[2].replace("-", " "))}</a>' for r in rp) + ".</p>"
    others = [(f"/sponsors/{PLAT_SLUG[v]}/", f"Brands sponsoring creators on {t}") for v, t in SPLATS if not (kind == "platform" and v == key)]
    others += [(f"/sponsors/{v}/", f"{t} brands that sponsor creators") for v, t in CATS if not (kind == "category" and v == key)]
    sections = [
        (f"{len(items)} {label.lower()} brands in the directory" if kind == "category" else f"{len(items)} brands that sponsor creators on {label}",
         f'<p class="sp-disclaimer">{DISCLAIMER}</p>' + table(["Brand", "Category", "Platforms", "Typical formats"], rows) + f"<p>{e(intro)}</p>"),
        ("Pitch angle ideas", "<ul>" + tips + "</ul>" + sponsor_tools_links() + rate_links),
        ("More sponsor lists", '<ul class="rq-links"><li><a href="/sponsors/">Full brand sponsor directory with search and filters</a></li>' + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in others) + "</ul>"),
    ]
    desc = f"{len(items)} well-known {'brands that sponsor creators on ' + label if kind == 'platform' else label.lower() + ' brands that sponsor creators'}, with platforms, placement formats and pitch angle ideas."
    return dict(path=path, name=title, chip="Sponsor directory", kind="sponsor", parent=("/sponsors/", "Sponsor directory"),
                title=title if len(title) <= 60 else title[:60], desc=desc, h1=h1,
                deck=f"Well-known brands {'running creator campaigns on ' + label if kind == 'platform' else 'in ' + label.lower()} , with platforms, formats and pitch ideas.".replace(" ,", ","),
                definition=f"This list shows well-known public brands {'that sponsor creators on ' + label if kind == 'platform' else 'in the ' + label.lower() + ' category that sponsor creators'}, with the platforms and placement formats they commonly use.",
                sections=sections, body=f'        <p class="sp-disclaimer">{DISCLAIMER}</p>\n', faq=[
                    (f"Are these brands affiliated with Billboard Slots?", "No. Brands shown are independent companies and are not affiliated with Billboard Slots."),
                    ("How were these brands chosen?", "They are well-known public brands that sponsor creators. The list is a demo and reference directory, not a list of partners."),
                    ("How do I contact these brands?", "Visit each brand's official website and use its official partnership or creator channels."),
                ], related=["/sponsors/", "/rates/", "/tools/pitch-email-generator/"])



# ------------------------------------------------------------------ rendering
_orig_names = bt.names


def render(p):
    if p["kind"] == "rate":
        p = dict(p, body=quick_calc(p["platform"], p["niche"]))
    out = bt.render(p)
    if p["kind"] == "ratehub":
        # hub cards are built into body; nothing else needed
        pass
    return out


def all_growth_pages():
    rate_pages = [rate_page(p, n, None) for p, n in PAGES]
    pages = [rates_hub(rate_pages)] + rate_pages + [sponsors_hub()]
    pages += [sponsor_landing("platform", k) for k, _ in SPLATS]
    pages += [sponsor_landing("category", k) for k, _ in CATS]
    return pages


# ------------------------------------------------------------------ wiring
FOOT_ADD = '<a href="/tools/creator-rate-calculator/">Rate calculator</a>'
LINKS = [("/rates/", "Sponsorship rates"), ("/sponsors/", "Sponsor directory"), ("/niches/", "Creator niches"), ("/compare/", "Comparisons")]


def add_footer_links():
    n = 0
    files = list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]
    for f in files:
        s = f.read_text(encoding="utf-8")
        o = s
        if 'href="/rates/"' not in s and FOOT_ADD in s:
            s = s.replace(FOOT_ADD, FOOT_ADD + "\n          " + "\n          ".join(f'<a href="{h}">{t}</a>' for h, t in LINKS), 1)
        if f == ROOT / "client" / "index.html":
            anchor = '<li><a href="/compare/">Creator sponsorship and monetization comparisons</a></li>'
            if 'href="/rates/"' not in s and anchor in s:
                s = s.replace(anchor, anchor + '<li><a href="/rates/">Creator sponsorship rates and CPM benchmarks</a></li><li><a href="/sponsors/">Brand sponsor directory for creators</a></li>', 1)
        if s != o:
            f.write_text(s, encoding="utf-8"); n += 1
    app = ROOT / "client" / "src" / "App.jsx"
    s = app.read_text(encoding="utf-8"); o = s
    fa = '<a href={BASE + "tools/creator-rate-calculator/"}>Rate calculator</a>'
    if 'BASE + "rates/"' not in s and fa in s:
        s = s.replace(fa, fa + "\n          " + "\n          ".join(f'<a href={{BASE + "{h[1:]}"}}>{t}</a>' for h, t in LINKS), 1)
    anchor = '            <li><a href={BASE + "compare/"}>Creator sponsorship and monetization comparisons</a></li>\n'
    if 'BASE + "sponsors/"' not in s and anchor in s:
        s = s.replace(anchor, anchor + '            <li><a href={BASE + "rates/"}>Creator sponsorship rates and CPM benchmarks</a></li>\n'
                      '            <li><a href={BASE + "sponsors/"}>Brand sponsor directory for creators</a></li>\n', 1)
    if s != o:
        app.write_text(s, encoding="utf-8"); n += 1
    return n


def sitemap(paths):
    sm_path = PUB / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    existing = set(re.findall(r"<loc>(.*?)</loc>", sm))
    add = []
    for pth in paths:
        u = SITE + pth
        if u not in existing:
            add += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{DATE}</lastmod>", "  </url>"]
            existing.add(u)
    # mark updated tool pages and homepage
    for u in [SITE + "/", SITE + "/tools/", SITE + "/tools/sponsorship-calculator/", SITE + "/tools/media-kit-generator/", SITE + "/tools/pitch-email-generator/"]:
        sm = re.sub(r"<loc>" + re.escape(u) + r"</loc>\s*<lastmod>[^<]*</lastmod>", f"<loc>{u}</loc>\n    <lastmod>{DATE}</lastmod>", sm)
    if add:
        sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
    sm_path.write_text(sm, encoding="utf-8")
    return len(re.findall(r"<loc>", sm))


def llms(pages):
    f = PUB / "llms.txt"
    txt = f.read_text(encoding="utf-8")
    txt = txt.replace("Copy it or save it as a PDF.", "Copy it, download it as a PNG, print or save it as a PDF, or share it with a link.")
    if "## Sponsorship rate benchmarks" in txt:
        txt = txt[:txt.index("## Sponsorship rate benchmarks")] + txt[txt.index("## Blog"):]
    block = ["## Sponsorship rate benchmarks", ""]
    for p in pages:
        if p["kind"] in ("ratehub", "rate"):
            block.append(f"- [{p['h1'][0].upper() + p['h1'][1:]}]({SITE}{p['path']}): {p['desc']}")
    block += ["", "## Brand sponsor directory", ""]
    for p in pages:
        if p["kind"] in ("sponsorhub", "sponsor"):
            block.append(f"- [{p['h1'][0].upper() + p['h1'][1:]}]({SITE}{p['path']}): {p['desc']}")
    block += ["", "- Exportable tools: the [media kit generator](https://billboardslots.com/tools/media-kit-generator/) downloads a PNG, prints or saves a PDF and copies a shareable link; the [sponsorship calculator](https://billboardslots.com/tools/sponsorship-calculator/) downloads a PNG rate card, copies a shareable rate card link and accepts ?platform= and ?niche= links; the [pitch email generator](https://billboardslots.com/tools/pitch-email-generator/) copies the pitch, opens it in a mail app and copies a shareable template link.", ""]
    txt = txt.replace("\n## Blog\n", "\n" + "\n".join(block) + "\n## Blog\n", 1)
    f.write_text(txt, encoding="utf-8")


CSS = """
/* Rates and sponsors */
.tg-made { font-size: 13px; font-weight: 600; color: #6d1fc0; margin: 12px 0 0; }
.tg-linkbtn { display: inline-flex; align-items: center; text-decoration: none; box-sizing: border-box; }
.rq-label { font-size: 15px; }
.rq-links { padding-left: 20px; }
.sp-filters { display: flex; flex-direction: column; gap: 10px; margin: 0 0 16px; }
.sp-filter-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.sp-filter-label { font-weight: 700; font-size: 14px; min-width: 120px; color: var(--ink-2, #4a3d5c); }
.sp-pill { font: inherit; font-size: 14px; font-weight: 600; padding: 8px 14px; min-height: 44px; border-radius: 999px; border: 1.5px solid #d9c4ee; background: #faf6fc; color: #6d1fc0; cursor: pointer; }
.sp-pill.is-on { background: #8e2fe3; border-color: #8e2fe3; color: #fff; }
.sp-pill:focus-visible { outline: 2px solid #e0219a; outline-offset: 2px; }
.sp-search { margin: 0 0 14px; max-width: 480px; }
.sp-count-row { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; font-weight: 600; }
.sp-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 8px 0 20px; }
.sp-card { border: 1px solid var(--line); border-radius: 16px; background: #fff; padding: 16px 18px; min-width: 0; overflow-wrap: anywhere; }
.sp-card h3 { margin: 0 0 4px; font-size: 19px; }
.sp-card p { margin: 4px 0; font-size: 15px; }
.sp-cat { display: inline-block; font-size: 13px !important; font-weight: 600; border-radius: 999px; background: #f3fbd6; border: 1px solid #c9f23a; padding: 2px 10px; }
.sp-disclaimer { border-left: 4px solid #ffa62b; background: #fff8ee; padding: 10px 14px; border-radius: 8px; font-size: 15px; }
.sp-empty { font-weight: 600; }
[hidden] { display: none !important; }
.rh-group h2 { font-size: 24px; margin: 24px 0 12px; }
@media (max-width: 700px) {
  .sp-grid { grid-template-columns: minmax(0, 1fr); }
  .sp-filter-label { min-width: 100%; }
}
@media print {
  .tg-made { display: block !important; }
}
"""


def css():
    f = PUB / "tools.css"
    s = f.read_text(encoding="utf-8")
    if "/* Rates and sponsors */" not in s:
        f.write_text(s.rstrip() + "\n" + CSS, encoding="utf-8")


def main():
    # register names for related links
    pages = all_growth_pages()
    extra = {p["path"]: p["name"] for p in pages}
    bt.names = lambda: dict(_orig_names(), **extra)
    for p in pages:
        assert len(p["title"]) <= 60, (p["path"], len(p["title"]), p["title"])
        if len(p["desc"]) > 165:
            print("long desc", len(p["desc"]), p["path"])
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
    css()
    print("growth pages:", len(pages), "rate pages:", sum(1 for p in pages if p["kind"] == "rate"), "brands:", len(BRANDS))
    print("wired:", add_footer_links())
    llms(pages)
    print("sitemap urls:", sitemap([p["path"] for p in pages]))


if __name__ == "__main__":
    main()

