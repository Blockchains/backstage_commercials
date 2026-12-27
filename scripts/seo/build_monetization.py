#!/usr/bin/env python3
"""Build the Billboard Slots monetization pages: /pricing/, /book/, /list-your-slot/.

Writes client/public/<page>/index.html using the shared blog/landing stylesheets, then applies
the unified UX shell (header, mobile menu, footer, conversion strip) from build_ux.py.
Idempotent: safe to run repeatedly.
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "client" / "public"
SITE = "https://billboardslots.com"
sys.path.insert(0, str(Path(__file__).resolve().parent))

NICHES = [("beauty", "Beauty"), ("tech", "Tech"), ("gaming", "Gaming"), ("fitness", "Fitness"), ("food", "Food & cooking"),
          ("finance", "Finance"), ("lifestyle", "Lifestyle & vlogs"), ("travel", "Travel"), ("education", "Education"), ("other", "Other")]
PLATFORMS = [("youtube", "YouTube"), ("tiktok", "TikTok"), ("instagram", "Instagram Reels"), ("twitch", "Twitch"),
             ("podcast", "Podcast / video podcast"), ("other", "Other")]
SLOTS = [("logo-panel", "Logo or brand panel in the background"), ("product-placement", "Physical product placed in the scene"),
         ("branded-set", "Branded shelf, poster or set piece"), ("full-background", "Full branded background / backdrop")]


def opts(items, first):
    return f'<option value="">{html.escape(first)}</option>' + "".join(f'<option value="{v}">{html.escape(t)}</option>' for v, t in items)


def head(path, title, desc, ld):
    url = SITE + path
    e = html.escape
    return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" href="/favicon.ico" sizes="any" />
    <link rel="shortcut icon" href="/favicon.ico" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="icon" type="image/png" sizes="48x48" href="/icon-48.png" />
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
    <link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preload" href="/fonts/inter-latin.ttf" as="font" type="font/ttf" crossorigin />
    <link rel="preload" href="/fonts/fredoka-latin.ttf" as="font" type="font/ttf" crossorigin />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{url}" />
    <meta property="og:type" content="website" />
    <meta property="og:site_name" content="Billboard Slots" />
    <meta property="og:locale" content="en_GB" />
    <meta property="og:url" content="{url}" />
    <meta property="og:title" content="{e(title)}" />
    <meta property="og:description" content="{e(desc)}" />
    <meta property="og:image" content="{SITE}/og-image.png" />
    <meta property="og:image:secure_url" content="{SITE}/og-image.png" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Billboard Slots: brand products placed in creator videos" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{e(title)}" />
    <meta name="twitter:description" content="{e(desc)}" />
    <meta name="twitter:image" content="{SITE}/og-image.png" />
    <meta name="twitter:image:alt" content="Billboard Slots: brand products placed in creator videos" />
    <meta name="theme-color" content="#8e2fe3" />
    <link rel="stylesheet" href="/blog/blog.css" />
    <link rel="stylesheet" href="/landing.css" />
    <link rel="stylesheet" href="/assets/monetization.css" />
    <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
    </script>
  </head>
  <body>
    <header class="header ux-header"></header>
    <main class="wrap lp-wrap mz-main">
      <article>
"""


TAIL = """      </article>
    </main>
    <footer class="footer ux-footer"></footer>
    <script src="/assets/monetization-config.js" defer></script>
    <script src="/assets/monetization.js" defer></script>
  </body>
</html>
"""


def org_graph(path, title, desc, extra):
    url = SITE + path
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "/#organization", "name": "Billboard Slots", "url": SITE + "/",
         "logo": {"@type": "ImageObject", "url": SITE + "/icon-512.png", "width": 512, "height": 512}},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#organization"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": title.split(":")[0].split("|")[0].strip(), "item": url}]},
    ] + extra}


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def faq_html(faqs):
    items = "\n".join(f'          <details class="lp-faq"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
    return f"""        <section class="lp-faqs" aria-labelledby="faq-h">
          <h2 id="faq-h">Frequently asked questions</h2>
{items}
        </section>
"""
PRICING_FAQ = [
    ("Is it free for creators to list a background slot?",
     "Yes. Listing a background slot is free. A 15% marketplace fee applies only when a slot is booked."),
    ("How is the platform fee calculated for brands?",
     "The creator payout is the budget you set for creators. Billboard Slots adds a transparent 15% platform fee on top, and the brief builder shows both amounts before you send anything."),
    ("Can agencies manage several client brands?",
     "Yes. The agency partner desk supports multi-client campaign planning, consolidated billing and custom creator rosters. Send a partner intake brief from the booking page."),
    ("How do I pay for a campaign?",
     "Build your brief on the booking page and send it by email, or download it as a PDF or JSON. When online checkout is enabled, a Proceed to Checkout button appears on the booking page."),
    ("What is a Featured Slot Boost?",
     "It is an optional paid promotion that puts a creator's listed background slot in front of more brands and agencies. Listing stays free without it."),
]


def pricing():
    path = "/pricing/"
    title = "Pricing: Creator Slots, Brand Campaigns & Agency Desk"
    desc = "Transparent Billboard Slots pricing: free creator listings with a 15% fee only when booked, brand campaign briefs and an agency multi-brand partner desk."
    offers = [
        {"@type": "Offer", "name": "Creator slot listing", "price": "0", "priceCurrency": "USD", "url": SITE + "/list-your-slot/",
         "description": "Free to list. 15% marketplace fee only when a slot is booked. Optional Featured Slot Boost.",
         "eligibleCustomerType": "Creators and influencers"},
        {"@type": "Offer", "name": "Brand campaign booking", "url": SITE + "/book/",
         "description": "Self-serve campaign brief or managed multi-creator campaign with a transparent 15% platform fee.",
         "eligibleCustomerType": "Brands and sponsors"},
        {"@type": "Offer", "name": "Agency multi-brand partner desk", "url": SITE + "/book/?role=agency",
         "description": "Multi-client campaign planning, consolidated billing, custom creator rosters and partner intake.",
         "eligibleCustomerType": "Agencies"},
    ]
    app = {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Billboard Slots", "url": SITE + "/",
           "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
           "description": "AI brand placement for creators, influencers, agencies and brands.",
           "offers": offers}
    ld = org_graph(path, title, desc, [app, faq_ld(PRICING_FAQ)])
    body = """        <header class="post-head lp-head">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Pricing</nav>
          <div class="chip">Pricing for creators, brands and agencies</div>
          <h1>Simple, transparent pricing for background billboard slots</h1>
          <p class="deck">Creators list background slots for free, brands book creator slots with a clear 15% platform fee, and agencies run multi-brand campaigns from one partner desk.</p>
        </header>
        <div class="mz-hero-actions">
          <a class="mz-btn mz-btn-primary" href="/book/">Book Slots</a>
          <a class="mz-btn mz-btn-outline" href="/list-your-slot/">List Your Slot</a>
        </div>

        <section class="mz-tiers" aria-label="Pricing tiers">
          <div class="mz-tier" data-testid="tier-creators">
            <h2>Creators</h2>
            <p class="mz-for">List background slots</p>
            <p class="mz-price">Free <small>to list</small></p>
            <ul>
              <li>List your background slots at no cost</li>
              <li><span data-fee-pct>15%</span> marketplace fee only when a slot is booked</li>
              <li>Build a shareable slot listing card with a suggested rate range</li>
              <li>Optional Featured Slot Boost</li>
            </ul>
            <div class="mz-tier-actions">
              <a class="mz-btn mz-btn-primary" href="/list-your-slot/">List Your Slot</a>
              <a class="mz-btn mz-btn-outline" data-stripe="featuredCreatorBoost" href="#" hidden>Get Featured Slot Boost</a>
            </div>
          </div>
          <div class="mz-tier mz-tier-brand" data-testid="tier-brands">
            <h2>Brands &amp; Sponsors</h2>
            <p class="mz-for">Book creator slots</p>
            <p class="mz-price">Creator budget <small>+ <span data-fee-pct>15%</span> platform fee</small></p>
            <ul>
              <li>Self-serve campaign brief builder with a live cost summary</li>
              <li>Transparent split: creator payout, platform fee and total</li>
              <li>Managed multi-creator campaign option, scoped from your brief</li>
              <li>Send by email, or download a PDF or JSON brief</li>
            </ul>
            <div class="mz-tier-actions">
              <a class="mz-btn mz-btn-pink" href="/book/">Build a Campaign Brief</a>
              <a class="mz-btn mz-btn-outline" data-stripe="brandCampaignDeposit" href="#" hidden>Pay Campaign Deposit</a>
            </div>
          </div>
          <div class="mz-tier mz-tier-agency" data-testid="tier-agencies">
            <h2>Agencies</h2>
            <p class="mz-for">Multi-brand partner desk</p>
            <p class="mz-price">Partner desk <small>scoped per roster</small></p>
            <ul>
              <li>Multi-client campaign planning across brands</li>
              <li>Consolidated billing for all client campaigns</li>
              <li>Custom creator rosters by niche and platform</li>
              <li>Dedicated partner intake</li>
            </ul>
            <div class="mz-tier-actions">
              <a class="mz-btn mz-btn-primary" href="/book/?role=agency">Start Agency Intake</a>
              <a class="mz-btn mz-btn-outline" data-stripe="agencyProMonthly" href="#" hidden>Subscribe to Agency Pro</a>
            </div>
          </div>
        </section>

        <section aria-labelledby="est-h">
          <h2 id="est-h">Campaign Cost &amp; Reach Estimator</h2>
          <p>Estimate creator payouts, the platform fee and total views for a background slot campaign. Enter your own CPM assumption (cost per 1,000 views).</p>
          <div class="mz-grid">
            <form class="mz-card mz-form" id="pe-form" novalidate>
              <div class="mz-field">
                <label for="pe-creators">Number of creators</label>
                <input id="pe-creators" name="creators" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 5" />
              </div>
              <div class="mz-field">
                <label for="pe-slots">Slots (videos) per creator</label>
                <input id="pe-slots" name="slots" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 2" />
              </div>
              <div class="mz-field">
                <label for="pe-views">Average views per video</label>
                <input id="pe-views" name="views" type="number" inputmode="numeric" min="0" step="1" placeholder="e.g. 25000" />
              </div>
              <div class="mz-field">
                <label for="pe-cpm">CPM assumption (USD per 1,000 views)</label>
                <input id="pe-cpm" name="cpm" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 12" />
              </div>
              <p class="mz-hint mz-full">Compare CPM planning ranges on the <a href="/rates/">sponsorship rate benchmarks</a>.</p>
            </form>
            <div class="mz-card mz-summary" aria-live="polite" data-testid="pricing-estimate">
              <h3>Estimate</h3>
              <dl class="mz-lines">
                <div class="mz-line"><dt>Total slots</dt><dd id="pe-total-slots">—</dd></div>
                <div class="mz-line"><dt>Estimated reach</dt><dd id="pe-reach">—</dd></div>
                <div class="mz-line"><dt>Creator payout estimate</dt><dd id="pe-payout">—</dd></div>
                <div class="mz-line"><dt>Platform fee (<span data-fee-pct>15%</span>)</dt><dd id="pe-fee">—</dd></div>
                <div class="mz-line mz-total"><dt>Total estimate</dt><dd id="pe-total">—</dd></div>
              </dl>
              <p class="mz-empty" id="pe-msg"></p>
              <div class="mz-actions"><a class="mz-btn mz-btn-primary" id="pe-book" href="/book/">Use This in a Booking Brief</a></div>
            </div>
          </div>
        </section>

        <section aria-labelledby="how-h">
          <h2 id="how-h">How booking works</h2>
          <ol class="mz-steps">
            <li><strong>Build a brief</strong>Brands and agencies set the goal, niche, creator count, budget and launch window on the booking page.</li>
            <li><strong>Match creator slots</strong>Creators list their background slots with a suggested rate range and slot type.</li>
            <li><strong>Confirm and launch</strong>Fees are shown before anything is agreed. The marketplace fee applies only when a slot is booked.</li>
          </ol>
        </section>
""" + faq_html(PRICING_FAQ) + """        <section class="lp-links" aria-labelledby="explore-h">
          <h2 id="explore-h">Explore more</h2>
          <ul>
            <li><a href="/book/">Book creator slots</a></li>
            <li><a href="/list-your-slot/">List your slot</a></li>
            <li><a href="/for-brands/">For brands</a></li>
            <li><a href="/for-agencies/">For agencies</a></li>
            <li><a href="/for-creators/">For creators</a></li>
            <li><a href="/tools/agency-campaign-planner/">Agency campaign planner</a></li>
          </ul>
        </section>
"""
    return path, head(path, title, desc, ld) + body + TAIL

def book():
    path = "/book/"
    title = "Book Creator Billboard Slots: Campaign Brief Builder"
    desc = "Build a brand or agency campaign brief for creator background billboard slots, see the creator payout, 15% platform fee and total, then send or download it."
    ld = org_graph(path, title, desc, [])
    body = f"""        <header class="post-head lp-head">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/pricing/">Pricing</a> / Book slots</nav>
          <div class="chip">For brands and agencies</div>
          <h1>Book creator slots: campaign brief builder</h1>
          <p class="deck">Configure your campaign, see a transparent pricing summary, then send the brief by email, download it as a PDF or JSON, or copy a shareable link.</p>
        </header>
        <div class="mz-grid">
          <form class="mz-card mz-form" id="bk-form" novalidate data-testid="booking-form">
            <div class="mz-field">
              <label for="bk-role">I am booking as</label>
              <select id="bk-role" name="role">{opts([("brand", "Brand / sponsor"), ("agency", "Agency")], "Choose one")}</select>
            </div>
            <div class="mz-field">
              <label for="bk-brand">Brand or agency name</label>
              <input id="bk-brand" name="brand" type="text" maxlength="120" placeholder="e.g. Your brand name" autocomplete="organization" />
            </div>
            <div class="mz-field">
              <label for="bk-url">Brand website URL</label>
              <input id="bk-url" name="url" type="url" inputmode="url" placeholder="https://yourbrand.com" autocomplete="url" />
            </div>
            <div class="mz-field">
              <label for="bk-email">Your contact email</label>
              <input id="bk-email" name="email" type="email" inputmode="email" placeholder="e.g. you@yourbrand.com" autocomplete="email" />
            </div>
            <div class="mz-field">
              <label for="bk-goal">Campaign goal</label>
              <select id="bk-goal" name="goal">{opts([("awareness", "Brand awareness"), ("launch", "Product launch"), ("consideration", "Consideration and traffic"), ("sales", "Sales and conversions")], "Choose a goal")}</select>
            </div>
            <div class="mz-field">
              <label for="bk-niche">Audience niche</label>
              <select id="bk-niche" name="niche">{opts(NICHES, "Choose a niche")}</select>
            </div>
            <div class="mz-field">
              <label for="bk-creators">Number of creators</label>
              <input id="bk-creators" name="creators" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 5" />
            </div>
            <div class="mz-field">
              <label for="bk-budget">Creator budget (USD)</label>
              <input id="bk-budget" name="budget" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 5000" />
            </div>
            <div class="mz-field">
              <label for="bk-launch">Target launch window</label>
              <select id="bk-launch" name="launch">{opts([("asap", "As soon as possible"), ("2-4-weeks", "In 2–4 weeks"), ("1-3-months", "In 1–3 months"), ("3-plus-months", "More than 3 months away")], "Choose a window")}</select>
            </div>
            <div class="mz-field mz-full">
              <label for="bk-notes">Campaign notes</label>
              <textarea id="bk-notes" name="notes" maxlength="1500" placeholder="Products to place, preferred platforms, markets, usage rights or exclusions"></textarea>
            </div>
          </form>
          <div class="mz-card mz-print-area" data-testid="booking-summary">
            <div class="mz-print-only"><h1>Billboard Slots campaign brief</h1><div id="bk-print-lines"></div></div>
            <div class="mz-summary mz-no-print" aria-live="polite">
              <h2 style="font-size:20px">Pricing summary</h2>
              <dl class="mz-lines">
                <div class="mz-line"><dt>Creators</dt><dd><span id="bk-creators">—</span></dd></div>
                <div class="mz-line"><dt>Creator payout estimate</dt><dd id="bk-payout">—</dd></div>
                <div class="mz-line"><dt>Average payout per creator</dt><dd id="bk-per">—</dd></div>
                <div class="mz-line"><dt>Platform fee (<span data-fee-pct>15%</span>)</dt><dd id="bk-fee">—</dd></div>
                <div class="mz-line mz-total"><dt>Total estimate</dt><dd id="bk-total">—</dd></div>
              </dl>
              <p class="mz-empty" id="bk-msg"></p>
            </div>
            <div class="mz-actions mz-no-print">
              <button class="mz-btn mz-btn-primary" type="button" id="bk-send" hidden>Send Brief to Billboard Slots</button>
              <a class="mz-btn mz-btn-pink" data-stripe="brandCampaignDeposit" href="#" hidden>Proceed to Checkout</a>
              <a class="mz-btn mz-btn-outline" data-stripe="agencyProMonthly" href="#" hidden>Subscribe to Agency Pro</a>
              <a class="mz-btn mz-btn-lime" id="bk-email-btn" href="mailto:hello@billboardslots.com" data-testid="booking-email">Send Booking Brief via Email</a>
              <button class="mz-btn mz-btn-outline" type="button" id="bk-print">Download Printable PDF Proposal</button>
              <button class="mz-btn mz-btn-outline" type="button" id="bk-json">Download JSON Brief</button>
              <button class="mz-btn mz-btn-outline" type="button" id="bk-share">Copy Shareable Brief Link</button>
            </div>
            <p class="mz-status mz-no-print" id="bk-status" role="status" aria-live="polite"></p>
            <p class="mz-note mz-no-print">Estimates are for planning. Final creator rates and scope are confirmed before any booking. Questions: <a data-contact-email href="mailto:hello@billboardslots.com">hello@billboardslots.com</a>.</p>
          </div>
        </div>
        <section class="lp-links" aria-labelledby="explore-h">
          <h2 id="explore-h">Explore more</h2>
          <ul>
            <li><a href="/pricing/">Pricing</a></li>
            <li><a href="/win-a-slot/">Spin to win a billboard slot</a></li>
            <li><a href="/list-your-slot/">List your slot (creators)</a></li>
            <li><a href="/tools/agency-brief-generator/">Agency brief and IO generator</a></li>
            <li><a href="/for-agencies/">For agencies</a></li>
            <li><a href="/for-brands/">For brands</a></li>
          </ul>
        </section>
"""
    return path, head(path, title, desc, ld) + body + TAIL


def listing():
    path = "/list-your-slot/"
    title = "List Your Slot: Creator Background Slot Listing Builder"
    desc = "Creators: list a background billboard slot for free, get a suggested rate range from your average views, and build a shareable, printable slot listing card."
    ld = org_graph(path, title, desc, [])
    body = """        <header class="post-head lp-head">
          <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/pricing/">Pricing</a> / List your slot</nav>
          <div class="chip">For creators and influencers</div>
          <h1>List your background slot</h1>
          <p class="deck">Free to list. Add your channel details to get a suggested rate range and a shareable slot listing card. A <span data-fee-pct>15%</span> marketplace fee applies only when a slot is booked.</p>
        </header>
        <div class="mz-grid">
          <form class="mz-card mz-form" id="ls-form" novalidate data-testid="listing-form">
            <div class="mz-field">
              <label for="ls-name">Creator or channel name</label>
              <input id="ls-name" name="name" type="text" maxlength="120" placeholder="e.g. Your channel name" />
            </div>
            <div class="mz-field">
              <label for="ls-channel">Channel URL</label>
              <input id="ls-channel" name="channel" type="url" inputmode="url" placeholder="https://youtube.com/@yourchannel" />
            </div>
            <div class="mz-field">
              <label for="ls-platform">Primary platform</label>
              <select id="ls-platform" name="platform">""" + opts(PLATFORMS, "Choose a platform") + """</select>
            </div>
            <div class="mz-field">
              <label for="ls-views">Average views per video</label>
              <input id="ls-views" name="views" type="number" inputmode="numeric" min="0" step="1" placeholder="e.g. 25000" />
            </div>
            <div class="mz-field">
              <label for="ls-niche">Niche</label>
              <select id="ls-niche" name="niche">""" + opts(NICHES, "Choose a niche") + """</select>
            </div>
            <div class="mz-field">
              <label for="ls-slot">Background slot type</label>
              <select id="ls-slot" name="slot">""" + opts(SLOTS, "Choose a slot type") + """</select>
            </div>
            <div class="mz-field">
              <label for="ls-email">Your contact email</label>
              <input id="ls-email" name="email" type="email" inputmode="email" placeholder="e.g. you@example.com" autocomplete="email" />
            </div>
            <div class="mz-field mz-full">
              <label for="ls-notes">Notes for brands</label>
              <textarea id="ls-notes" name="notes" maxlength="1500" placeholder="Audience location, upload schedule, scenes available for placement"></textarea>
            </div>
          </form>
          <div class="mz-card">
            <div class="mz-summary" aria-live="polite" data-testid="listing-rate">
              <h2 style="font-size:20px">Suggested rate range</h2>
              <dl class="mz-lines">
                <div class="mz-line"><dt>Suggested rate per video</dt><dd id="ls-range">—</dd></div>
                <div class="mz-line"><dt>Your payout after <span data-fee-pct>15%</span> fee</dt><dd id="ls-net">—</dd></div>
              </dl>
              <p class="mz-empty" id="ls-msg"></p>
            </div>
            <div class="mz-listing-card mz-print-area" id="ls-card" data-testid="listing-card" style="margin-top:16px">
              <span class="mz-lc-brand">Billboard Slots · Creator Slot Listing</span>
              <h3 id="lc-name">Your creator name</h3>
              <div id="lc-channel">Channel URL not set</div>
              <dl>
                <div><dt>Platform</dt><dd id="lc-platform">Not specified</dd></div>
                <div><dt>Average views</dt><dd id="lc-views">—</dd></div>
                <div><dt>Niche</dt><dd id="lc-niche">Not specified</dd></div>
                <div><dt>Slot type</dt><dd id="lc-slot">Not specified</dd></div>
                <div><dt>Suggested rate</dt><dd id="lc-rate">Add average views</dd></div>
              </dl>
              <div class="mz-lc-foot">billboardslots.com/list-your-slot/</div>
            </div>
            <div class="mz-actions mz-no-print">
              <button class="mz-btn mz-btn-primary" type="button" id="ls-send" hidden>Submit Listing to Billboard Slots</button>
              <a class="mz-btn mz-btn-pink" data-stripe="featuredCreatorBoost" href="#" hidden>Get Featured Slot Boost</a>
              <a class="mz-btn mz-btn-lime" id="ls-email-btn" href="mailto:hello@billboardslots.com" data-testid="listing-email">Send Listing via Email</a>
              <button class="mz-btn mz-btn-outline" type="button" id="ls-print">Print / Save Listing Card (PDF)</button>
              <button class="mz-btn mz-btn-outline" type="button" id="ls-json">Download Listing Packet (JSON)</button>
              <button class="mz-btn mz-btn-outline" type="button" id="ls-share">Copy Shareable Listing Link</button>
            </div>
            <p class="mz-status mz-no-print" id="ls-status" role="status" aria-live="polite"></p>
            <p class="mz-note mz-no-print">Questions: <a data-contact-email href="mailto:hello@billboardslots.com">hello@billboardslots.com</a>. Price your slots in more detail with the <a href="/tools/sponsorship-calculator/">sponsorship calculator</a>.</p>
          </div>
        </div>
        <section class="lp-links" aria-labelledby="explore-h">
          <h2 id="explore-h">Explore more</h2>
          <ul>
            <li><a href="/pricing/">Pricing</a></li>
            <li><a href="/rates/">Rate benchmarks</a></li>
            <li><a href="/tools/media-kit-generator/">Media kit generator</a></li>
            <li><a href="/tools/slot-preview-mockup/">Slot preview mockup</a></li>
            <li><a href="/for-creators/">For creators</a></li>
          </ul>
        </section>
"""
    return path, head(path, title, desc, ld) + body + TAIL


PAGES = [pricing, book, listing]


def build():
    n = 0
    for fn in PAGES:
        path, doc = fn()
        d = PUB / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        f = d / "index.html"
        if not f.exists() or f.read_text(encoding="utf-8") != doc:
            f.write_text(doc, encoding="utf-8")
            n += 1
    import build_ux
    build_ux.main()
    return n


if __name__ == "__main__":
    print("monetization pages written:", build())
