#!/usr/bin/env python3
"""Build the Billboard Slots free creator tools hub, three shareable tools, creator niche pages
and comparison pages. Writes static HTML into client/public/<path>/index.html, adds the new URLs
to client/public/sitemap.xml and client/public/llms.txt, and adds footer/homepage links.
Idempotent: safe to run repeatedly. Run after scripts/seo/build_pages.py."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "client" / "public"
SITE = "https://billboardslots.com"
DATE = "2026-12-21"
e = html.escape

TOOLS = [
    ("/tools/sponsorship-calculator/", "Sponsorship & background placement rate calculator",
     "Estimate low, mid and high fees for a standard sponsored segment and for recurring background billboard slots, from your own views and CPM assumptions."),
    ("/tools/media-kit-generator/", "Instant creator media kit & background slot card",
     "Build a one-page media kit that lists your channel, audience and the background slots you offer (desk, shelf, wall frame, monitor banner). Copy it or save it as a PDF."),
    ("/tools/pitch-email-generator/", "Brand sponsorship & background placement pitch generator",
     "Generate three outreach emails for brands: a cold pitch, a recurring monthly background package and a polite follow-up, each ready to copy and edit."),
    ("/tools/creator-rate-calculator/", "Creator rate calculator for brand deals",
     "Work out a product placement or brand deal quote from your own base rate, videos, usage rights, exclusivity and add-ons."),
]

NICHES = []
COMPARES = []


def table(headers, rows, stack=True):
    cls = "tg-table tg-stack" if stack else "tg-table"
    h = "".join(f"<th>{e(x)}</th>" for x in headers)
    body = []
    for r in rows:
        tds = "".join(f'<td data-label="{e(headers[i])}">{c}</td>' for i, c in enumerate(r))
        body.append(f"<tr>{tds}</tr>")
    return f'<div class="tg-scroll"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def A(href, text):
    return f'<a href="{href}">{e(text)}</a>'


# ------------------------------------------------------------------ niche pages
def niche(path, name, title, desc, h1, deck, definition, sections, faq, related):
    NICHES.append(dict(path=path, name=name, title=title, desc=desc, h1=h1, deck=deck, definition=definition,
                       sections=sections, faq=faq, related=related, parent=("/niches/", "Creator niches"), kind="niche"))


TOOLLINKS = ("<p>Useful free tools: " + A("/tools/sponsorship-calculator/", "sponsorship and background placement rate calculator")
             + ", " + A("/tools/media-kit-generator/", "media kit and background slot card generator") + " and "
             + A("/tools/pitch-email-generator/", "brand pitch email generator") + ".</p>")

niche(
    "/niches/tech-youtubers/", "Tech YouTubers",
    "Tech YouTuber Sponsorships: Background Billboard Slots",
    "How tech YouTubers can sell background billboard slots on desks, shelves and monitor walls, price them from views, and pitch gadget and software brands.",
    "Background billboard slots for tech YouTubers",
    "Turn the desk, shelves and screens behind you into sponsor inventory you can show brands before they commit.",
    "A background billboard slot is a fixed spot in a creator's set, such as a desk corner, shelf or wall frame, where a brand's product or logo appears naturally across many videos.",
    [
        ("Why tech channels suit background slots",
         "<p>Tech reviews, desk setups, tutorials and unboxings are usually filmed from one steady camera position with the creator talking to the lens. That leaves a large, stable background: the desk surface, shelving, pegboards and monitor walls. A product placed there stays visible for long stretches without interrupting the review, and the same spot appears in every video shot in that setup.</p>"
         "<p>Tech audiences also expect to see gear. A keyboard, headphones, a charger or a software logo on a monitor looks like part of the setup rather than an advert break.</p>"),
        ("Background slots in a typical tech setup",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Desk surface, left or right of the keyboard", "Headphones, chargers, small gadgets, drinks", "Hardware and accessory brands", "Keep hands and cables from covering it"],
             ["Shelf or pegboard behind the presenter", "Boxed products, collectibles, speakers", "Brands that want packaging visible", "Use even lighting so labels stay readable"],
             ["Wall frame or poster", "Brand artwork, campaign visuals", "Software, apps and services", "Agree the artwork and approval process"],
             ["Secondary monitor or screen", "App interfaces, logos, banners", "SaaS and app brands", "Screen glare and refresh flicker"],
             ["Workbench or B-roll table", "Tools, components, devices", "Maker and repair channels", "Keep it in frame during cutaways"],
         ])),
        ("Pricing a tech background slot",
         "<p>Start from your average views per video and the CPM you would normally use for a sponsored segment, then decide what share of a full sponsored segment a background slot is worth to you. Because one slot can run across several uploads in a month, many creators quote background slots as a monthly package rather than per video. The "
         + A("/tools/sponsorship-calculator/", "sponsorship calculator") + " shows a low, mid and high range for both options using your own numbers.</p>"
         "<ul><li><strong>Per video:</strong> simple for a single launch or review.</li>"
         "<li><strong>Monthly package:</strong> one slot across every upload in a month, often easier for brands to budget.</li>"
         "<li><strong>Add-ons:</strong> a verbal mention, a pinned comment link or usage rights for the brand's own channels.</li></ul>"),
        ("Pitching tech brands",
         "<p>Send a short clip or still from your usual setup with the product placed in the slot you are offering, plus your average views, audience region and the package you propose. Billboard Slots places a brand's product into a video you already made, so you can prepare that example without reshooting. Then use the "
         + A("/tools/pitch-email-generator/", "pitch generator") + " to draft the email and the " + A("/tools/media-kit-generator/", "media kit generator")
         + " to list your slots.</p><p>Disclose paid placements as required in your country and on YouTube. See " + A("/platforms/youtube/", "YouTube product placement for creators")
         + " and " + A("/verticals/tech/", "tech product placement ideas") + ".</p>" + TOOLLINKS),
    ],
    [
        ("What is a background billboard slot on a tech channel?", "It is a fixed place in your filming setup, such as a desk corner, shelf, wall frame or secondary monitor, where a sponsor's product or logo appears across your videos."),
        ("Can I sell the same slot to different brands?", "Yes, but not at the same time if you agreed exclusivity. Many creators rotate brands monthly or keep separate slots for non-competing categories."),
        ("Should background slots be priced per video or per month?", "Both work. Monthly packages suit recurring background slots because the same setup appears in every upload; per-video pricing suits one-off launches."),
        ("Do I need to reshoot to show a brand its product in my setup?", "No. Billboard Slots places a product image into a video you already made, so you can prepare a placed example from existing footage."),
        ("Do background placements need disclosure?", "A paid placement is a commercial relationship. Follow the disclosure rules that apply in your country and the platform's branded content settings."),
    ],
    ["/verticals/tech/", "/platforms/youtube/", "/compare/background-ads-vs-midroll-sponsors/"],
)

niche(
    "/niches/gaming-streamers/", "Gaming streamers",
    "Gaming Streamer Sponsorships: Background Billboard Slots",
    "How Twitch, Kick and YouTube gaming streamers can sell background slots on shelves, LED walls and desk setups, package them monthly, and pitch gaming brands.",
    "Background billboard slots for gaming streamers",
    "Your stream layout already has fixed background space. Package it as sponsor slots that run for a whole month of streams.",
    "For streamers, a background billboard slot is a physical or on-screen spot behind or beside the camera, such as a shelf, LED panel or desk edge, where a sponsor's product or logo stays visible during streams.",
    [
        ("Where sponsors fit in a stream layout",
         "<p>Most streams use a consistent camera angle and overlay. The background behind the streamer, the desk and any shelves or light panels stay in shot for hours at a time, and clips cut from the stream carry the same background. That makes background slots a natural fit for long sessions and for highlights posted later.</p>"),
        ("Background slots in a gaming setup",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Shelf behind the streamer", "Collectibles, boxed peripherals, drinks", "Peripheral, snack and drink brands", "RGB lighting can shift product colours"],
             ["Desk edge beside the keyboard", "Mice, controllers, cans, figurines", "Hardware and energy drink brands", "Keep it clear of the microphone arm"],
             ["LED panel or light box on the wall", "Brand artwork or logo", "Game publishers and services", "Brightness that distracts from gameplay"],
             ["Poster or framed print", "Campaign art, key art", "Publishers around launches", "Agree dates around release windows"],
             ["Physical product next to the monitor", "Headsets, speakers, handhelds", "Audio and accessory brands", "Avoid blocking facecam framing"],
         ])),
        ("Packaging slots for streams",
         "<p>Streamers usually sell by time rather than by video: a slot for a month of streams, a launch week, or a tournament run. Quote the hours you stream, your average concurrent viewers and the clips you post afterwards. The " + A("/tools/sponsorship-calculator/", "sponsorship calculator")
         + " accepts average viewers per stream and shows a range for a recurring background package.</p>"
         "<ul><li>Offer one or two background slots so the setup does not look cluttered.</li>"
         "<li>Keep category exclusivity clear, for example one energy drink brand at a time.</li>"
         "<li>Include clips and VODs in the package, because they keep the placement visible after the stream ends.</li></ul>"),
        ("Pitching gaming brands",
         "<p>Show the brand a frame from a recent stream with its product placed in the slot, using footage you already recorded. Add your schedule, average viewers and the monthly package. See " + A("/platforms/twitch/", "product placement for Twitch streamers")
         + " and " + A("/verticals/gaming/", "gaming product placement ideas") + " for scene tips.</p>" + TOOLLINKS),
    ],
    [
        ("Which background slots work best on stream?", "Stable spots that stay in frame for the whole stream, such as a shelf behind you, the desk edge beside your keyboard, or a wall panel, usually work best."),
        ("How do streamers usually sell background slots?", "Often as a time-based package, such as a month of streams or a launch period, sometimes with clips and VODs included."),
        ("Can a background slot appear in clips too?", "Yes. Clips and highlights cut from the stream keep the same background, which extends how long the placement is seen."),
        ("Should I limit how many sponsors appear in my setup?", "Yes. One or two clear slots keep the stream readable and make each sponsor more visible."),
        ("Do I need to disclose sponsor placements on stream?", "Paid placements are commercial relationships. Use the platform's branded content tools and follow the rules in your country."),
    ],
    ["/verticals/gaming/", "/platforms/twitch/", "/compare/passive-creator-monetization-options/"],
)

niche(
    "/niches/finance-creators/", "Finance creators",
    "Finance Creator Sponsorships and Background Brand Slots",
    "How finance and investing creators can offer background brand slots, keep claims accurate, price placements from views, and pitch fintech and finance brands.",
    "Sponsorships and background brand slots for finance creators",
    "Offer finance brands a steady, professional presence in your videos while keeping your content clear and compliant.",
    "A background brand slot for finance creators is a fixed spot in the filming setup, such as a bookshelf, desk or screen, where a sponsor's brand appears without interrupting the explanation.",
    [
        ("Background slots in finance content",
         "<p>Finance explainers, market updates and budgeting videos are often filmed at a desk or in a home office with bookshelves, plants and monitors in the background. A sponsor's product, branded notebook, or logo on a screen can sit there calmly while you explain a topic.</p>"),
        ("Slot ideas for finance and investing channels",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Bookshelf behind the presenter", "Branded books, awards-style plaques, small devices", "Education and fintech brands", "Avoid implying endorsement of investment returns"],
             ["Desk beside notes or laptop", "Cards, notebooks, phones showing an app", "Banking, budgeting and card brands", "Never show real account details"],
             ["Wall frame or print", "Brand artwork", "Services and apps", "Keep wording factual"],
             ["Monitor showing a dashboard", "App screens, brand logos", "Software and data tools", "Use demo data only"],
         ])),
        ("Keep claims accurate",
         "<p>Financial products are regulated in many countries, and promotions can be subject to specific rules. Keep sponsor wording factual, avoid promises about returns, and check whether a brand needs its own compliance approval before a placement goes live. Agree who signs off on the final video in writing.</p>"),
        ("Pricing and pitching",
         "<p>Finance audiences are often valuable to brands, but price from your own average views and the CPM you are comfortable quoting. Use the " + A("/tools/sponsorship-calculator/", "sponsorship calculator")
         + " to compare a standard sponsored segment with a recurring background slot, and build a one-page overview with the " + A("/tools/media-kit-generator/", "media kit generator") + ".</p>"
         "<p>Include a placed example from a video you already made, your audience region, and a clear note on how the placement will be disclosed.</p>" + TOOLLINKS),
    ],
    [
        ("Can finance creators use background brand slots?", "Yes. A bookshelf, desk or monitor can carry a sponsor's brand while you explain a topic, as long as the placement is disclosed and claims stay accurate."),
        ("Are there extra rules for promoting financial products?", "Often yes. Financial promotions are regulated in many countries, so check local rules and ask the brand whether compliance approval is needed."),
        ("What should I avoid showing in a finance placement?", "Real account details, personal data and any wording that promises investment returns."),
        ("How should I price a finance background slot?", "Start from your average views and your own CPM assumption, then decide the share of a sponsored segment the slot is worth. The sponsorship calculator shows a range."),
        ("What should a finance pitch include?", "A placed example, average views, audience region, the package you propose, and how the placement will be disclosed and approved."),
    ],
    ["/for-creators/", "/blog/disclosure-rules-for-product-placement/", "/compare/product-placement-vs-affiliate-links/"],
)

niche(
    "/niches/fitness-creators/", "Fitness creators",
    "Fitness Creator Sponsorships: Gym Background Brand Slots",
    "How fitness creators can sell background slots in home gyms and studios, price monthly packages, and pitch fitness and nutrition brands.",
    "Background brand slots for fitness creators",
    "Put sponsor products where your audience already looks: the rack, bench, shelf and wall of your training space.",
    "A background brand slot for fitness creators is a fixed spot in a gym or studio, such as an equipment rack, bench or shelf, where a sponsor's product appears during workouts and tutorials.",
    [
        ("Why fitness videos suit background slots",
         "<p>Workout follow-alongs, form tutorials and gym vlogs often use a wide, steady shot so viewers can see the full movement. The background of a home gym or studio, with racks, benches, shelves and walls, stays visible throughout. Products placed there are seen repeatedly without interrupting the exercise.</p>"),
        ("Slot ideas for gyms and studios",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Shelf or rack behind the training area", "Supplement tubs, bottles, folded apparel", "Nutrition and apparel brands", "Keep labels facing the camera"],
             ["Bench or mat edge", "Water bottles, towels, resistance bands", "Drinkware and equipment brands", "Movement can knock items out of place"],
             ["Wall or mirror area", "Brand posters, banners", "Apps and gyms", "Mirror reflections of the camera"],
             ["Entry or storage corner", "Shoes, bags, equipment", "Footwear and equipment brands", "Keep it lit evenly"],
         ])),
        ("Match products to your training style",
         "<p>A placement feels natural when the product belongs in the space: a bottle beside the mat, a tub on the shelf, shoes near the rack. Avoid products that clash with the advice you give. See " + A("/verticals/fitness/", "fitness product placement ideas") + " for more examples.</p>"),
        ("Pricing and pitching",
         "<p>Fitness creators often publish several workouts a week from the same space, which suits a monthly background package. Estimate a range with the " + A("/tools/sponsorship-calculator/", "sponsorship calculator")
         + ", list your slots with the " + A("/tools/media-kit-generator/", "media kit generator") + ", and draft outreach with the " + A("/tools/pitch-email-generator/", "pitch generator") + ".</p>" + TOOLLINKS),
    ],
    [
        ("Where can fitness creators place sponsor products?", "On shelves or racks behind the training area, beside a bench or mat, on a wall, or in a storage corner that stays in the wide shot."),
        ("Do background slots interrupt workouts?", "No. The product stays in the background while you demonstrate the movement, so the tutorial is not broken up."),
        ("Is a monthly package a good fit for fitness channels?", "Often yes, because many fitness creators film several sessions a week in the same space."),
        ("How do I show a brand its product in my gym?", "Place the product image into a workout video you already recorded with Billboard Slots and send the finished example."),
        ("Should fitness placements be disclosed?", "Yes. Paid placements are commercial relationships and should be disclosed according to local rules and platform settings."),
    ],
    ["/verticals/fitness/", "/platforms/instagram/", "/compare/background-ads-vs-midroll-sponsors/"],
)

niche(
    "/niches/cooking-creators/", "Cooking creators",
    "Cooking Creator Sponsorships: Kitchen Background Slots",
    "How cooking and food creators can offer background slots on counters, shelves and splashbacks, keep food shots clean, price placements, and pitch food brands.",
    "Background brand slots for cooking creators",
    "Kitchen counters, shelves and splashbacks give food brands a natural place in recipes you already film.",
    "A background brand slot for cooking creators is a fixed spot in the kitchen set, such as a counter corner, open shelf or splashback, where a sponsor's product appears during recipes.",
    [
        ("Kitchen backgrounds are built for products",
         "<p>Recipe videos are usually filmed from above or from a steady front angle. Counters, open shelving, splashbacks and windowsills stay in frame while ingredients are prepared. Packaged foods, sauces, drinks and small appliances belong in a kitchen, so a placement looks like part of the set.</p>"),
        ("Slot ideas for cooking sets",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Counter corner behind the board", "Sauces, oils, packaged ingredients, jars", "Food and drink brands", "Steam and splashes on labels"],
             ["Open shelf or rack", "Pantry products, mugs, cookware", "Pantry and kitchenware brands", "Keep the shelf tidy"],
             ["Splashback or wall", "Small signs, framed brand art", "Appliance and meal-kit brands", "Reflections from glossy tiles"],
             ["Side counter with appliances", "Blenders, air fryers, coffee machines", "Appliance brands", "Power cables in shot"],
         ])),
        ("Keep the recipe clear",
         "<p>Place sponsor products away from the main chopping and cooking area so hands, bowls and steam do not cover them. If the sponsored product is also an ingredient, show it naturally as part of the recipe and disclose the partnership.</p>"),
        ("Pricing and pitching",
         "<p>Food brands often plan around seasons and launches, so offer both single-recipe placements and monthly background packages. Use the " + A("/tools/sponsorship-calculator/", "sponsorship calculator")
         + " to set a range, and see " + A("/verticals/food/", "food and drink product placement ideas") + " for scene tips.</p>" + TOOLLINKS),
    ],
    [
        ("Where do sponsor products fit in cooking videos?", "On a counter corner behind the chopping board, on open shelves, on the splashback wall, or on a side counter with appliances."),
        ("Can a sponsored product be used in the recipe?", "Yes, if it fits naturally. Show it as part of the cooking and disclose the partnership."),
        ("How do I keep a background placement visible while cooking?", "Place it away from the main work area so hands, bowls and steam do not block it."),
        ("Do food brands book seasonal placements?", "Many plan around seasons and launches, so offering both single-recipe and monthly options gives them flexibility."),
        ("How can I pitch a food brand without reshooting?", "Place the brand's product into a recipe video you already filmed and send the placed example with your package."),
    ],
    ["/verticals/food/", "/platforms/tiktok/", "/compare/product-placement-vs-affiliate-links/"],
)

niche(
    "/niches/podcast-studios/", "Podcast studios",
    "Video Podcast Sponsorships: Studio Background Brand Slots",
    "How video podcasters can sell background slots on studio shelves, back walls and desk fronts, package them per episode or season, and pitch sponsors.",
    "Background brand slots for video podcast studios",
    "Video podcasts are filmed in one set for hours of footage. Turn the studio background into sponsor slots sold by episode or season.",
    "A background brand slot for video podcasts is a fixed spot in the studio set, such as a shelf, back wall or desk front, where a sponsor's product or logo appears behind the hosts.",
    [
        ("Why video podcasts suit background slots",
         "<p>Video podcasts and interviews are recorded in a fixed studio with cameras on the hosts for the whole conversation. Shelves, back walls, neon signs and the front of the desk stay visible for long periods, and short clips posted to social platforms carry the same set.</p>"),
        ("Slot ideas for podcast studios",
         table(["Slot", "What fits", "Best for", "Watch out for"], [
             ["Shelf behind the hosts", "Products, books, collectibles, drinks", "Consumer brands", "Microphones and arms crossing the shelf"],
             ["Back wall or acoustic panel", "Logos, framed brand art, neon-style signs", "Apps, services and media brands", "Keep the design readable at small sizes"],
             ["Desk front facing the camera", "Logo panel or sponsor card", "Title sponsors", "Agree size so it does not dominate"],
             ["Table between hosts", "Mugs, cans, small products", "Drink and snack brands", "Hosts moving items during recording"],
         ])),
        ("Selling by episode or season",
         "<p>Podcasts release on a schedule, so sponsors often think in episodes, months or seasons. Offer a background slot for a set number of episodes, and mention clips if you publish them. The " + A("/tools/sponsorship-calculator/", "sponsorship calculator")
         + " includes a video podcast preset and lets you set the number of episodes in a package.</p>"),
        ("Pitching podcast sponsors",
         "<p>Send a still from your studio with the sponsor placed in the slot, your average downloads or views per episode, audience region, and the episode package. Build the overview with the " + A("/tools/media-kit-generator/", "media kit generator")
         + " and draft the email with the " + A("/tools/pitch-email-generator/", "pitch generator") + ".</p>" + TOOLLINKS),
    ],
    [
        ("What background slots work in a podcast studio?", "Shelves behind the hosts, the back wall or acoustic panels, the desk front facing the camera, and the table between hosts."),
        ("Should podcast slots be sold per episode or per season?", "Either works. Episode, monthly or season packages match how podcasts publish and how sponsors plan."),
        ("Do clips help sell a studio slot?", "Yes. Short clips posted to social platforms carry the same studio background, which extends the placement."),
        ("How many sponsors should appear in one set?", "Keep it limited so each sponsor stays visible and the studio still looks natural."),
        ("What should a podcast sponsorship pitch include?", "A placed studio still or clip, average views or downloads, audience region, the episode package and disclosure plans."),
    ],
    ["/for-creators/", "/blog/creator-rates-pricing-product-placement/", "/compare/passive-creator-monetization-options/"],
)


def compare(path, name, title, desc, h1, deck, definition, sections, faq, related):
    COMPARES.append(dict(path=path, name=name, title=title, desc=desc, h1=h1, deck=deck, definition=definition,
                         sections=sections, faq=faq, related=related, parent=("/compare/", "Comparisons"), kind="compare"))


compare(
    "/compare/background-ads-vs-midroll-sponsors/", "Background ads vs mid-roll sponsors",
    "Background Ads vs Mid-Roll Sponsors: Creator Comparison",
    "Compare background billboard slots with mid-roll sponsor segments for creators: viewer experience, pricing, production effort, disclosure and when to use each.",
    "Background ads vs mid-roll sponsor segments",
    "Two ways to earn from sponsors in the same video, compared side by side for creators.",
    "A mid-roll sponsor segment is a spoken or edited section of a video dedicated to a brand, while a background ad or billboard slot places the brand's product or logo in the scene behind the creator.",
    [
        ("Side-by-side comparison",
         table(["Factor", "Background billboard slot", "Mid-roll sponsor segment"], [
             ["Where it appears", "In the scene: desk, shelf, wall, monitor or studio set", "A dedicated segment, often read by the creator"],
             ["Viewer experience", "Stays in the background while the content continues", "Pauses the main content for the message"],
             ["Time on screen", "Can last for long stretches of the video", "Usually a short, fixed segment"],
             ["Repeat use", "The same slot can run across many uploads or streams", "Usually tied to one video"],
             ["Production effort", "Needs a stable scene and a clear slot", "Needs a script, read and edit"],
             ["Pricing basis", "Often quoted per month or per package of videos", "Often quoted per video or per segment"],
             ["Disclosure", "Paid placement, disclose as required", "Paid segment, disclose as required"],
         ])),
        ("When a background slot fits better",
         "<ul><li>Your videos use a steady camera and a consistent set.</li>"
         "<li>You publish regularly, so a monthly slot has many chances to be seen.</li>"
         "<li>Your audience dislikes interruptions, such as tutorials, streams or podcasts.</li>"
         "<li>The brand wants a natural presence rather than a sales message.</li></ul>"),
        ("When a mid-roll segment fits better",
         "<ul><li>The brand needs an explanation, an offer code or a call to action.</li>"
         "<li>The product is a service or app that is hard to show physically.</li>"
         "<li>The deal is a one-off campaign tied to a single video.</li></ul>"
         "<p>Many creators combine both: a background slot for ongoing presence and a short mention when the brand wants a message delivered.</p>"),
        ("Compare the numbers with your own inputs",
         "<p>The " + A("/tools/sponsorship-calculator/", "sponsorship and background placement rate calculator")
         + " estimates a low, mid and high range for a standard sponsored segment and for a recurring background package, using the views, CPM and package size you enter. For what shapes fees in general, see "
         + A("/blog/creator-rates-pricing-product-placement/", "creator rates and pricing for product placement") + ".</p>" + TOOLLINKS),
    ],
    [
        ("What is the difference between a background ad and a mid-roll sponsor?", "A mid-roll sponsor is a dedicated segment in the video, while a background ad places the brand in the scene behind the creator while the content continues."),
        ("Do background slots replace mid-roll sponsors?", "Not necessarily. Many creators offer both, using background slots for ongoing presence and segments when a brand needs a message."),
        ("How are background slots usually priced?", "Often as a monthly or multi-video package, because the same slot appears across many uploads or streams."),
        ("Are background placements less disruptive?", "They stay in the background rather than pausing the content, which suits tutorials, streams and podcasts."),
        ("Do both formats need disclosure?", "Yes. Both are paid commercial relationships and should be disclosed according to local rules and platform settings."),
    ],
    ["/tools/sponsorship-calculator/", "/for-creators/", "/compare/passive-creator-monetization-options/"],
)

compare(
    "/compare/product-placement-vs-affiliate-links/", "Product placement vs affiliate links",
    "Product Placement vs Affiliate Links for Creators",
    "Product placement vs affiliate links for creators: how each earns, what brands pay for, effort, tracking, disclosure and how to combine both in one deal.",
    "Product placement vs affiliate links",
    "One pays for presence in your video, the other pays for sales. Here is how they compare and how to use both.",
    "Product placement pays a creator for a brand appearing in their video, while affiliate links pay a commission when viewers buy through the creator's tracked link.",
    [
        ("Side-by-side comparison",
         table(["Factor", "Product placement", "Affiliate links"], [
             ["How you earn", "A fee agreed with the brand for the placement", "A commission on sales or sign-ups through your link"],
             ["When you get paid", "Usually agreed upfront or on delivery", "After tracked sales are confirmed"],
             ["Income predictability", "Known once the deal is agreed", "Depends on viewer purchases"],
             ["What the brand gets", "Its product seen inside your content", "Measurable sales or leads"],
             ["Where it lives", "In the video itself", "In descriptions, comments, bios or pinned posts"],
             ["Tracking", "Views, watch time and brand lift studies", "Clicks, conversions and commission reports"],
             ["Disclosure", "Disclose the paid partnership", "Disclose the affiliate relationship"],
         ])),
        ("Strengths of each",
         "<p><strong>Product placement</strong> gives you a fee that does not depend on whether viewers buy, and it works for brands that want awareness. <strong>Affiliate links</strong> cost little to set up and can keep earning from older videos, but income depends on purchases and programme terms.</p>"),
        ("Combining both in one deal",
         "<ul><li>Place the product in the video and add an affiliate or tracked link in the description.</li>"
         "<li>Agree a base placement fee plus a commission, so both sides share the upside.</li>"
         "<li>Use a discount code to connect views with sales.</li></ul>"
         "<p>See " + A("/blog/attribution-for-product-placement/", "attribution for product placement") + " and "
         + A("/blog/shoppable-video-and-social-commerce/", "shoppable video and social commerce") + " for more on tracking.</p>"),
        ("Prepare a placement pitch",
         "<p>Show the brand its product in one of your videos with Billboard Slots, then lay out your fee with the " + A("/tools/creator-rate-calculator/", "creator rate calculator")
         + " or estimate a range with the " + A("/tools/sponsorship-calculator/", "sponsorship calculator") + ".</p>" + TOOLLINKS),
    ],
    [
        ("Is product placement better than affiliate links?", "Neither is always better. Placement gives an agreed fee for the brand appearing in your video, while affiliate links pay commission based on sales."),
        ("Can I use product placement and affiliate links together?", "Yes. Many deals combine a placement fee with a tracked link or discount code."),
        ("Which is more predictable for creators?", "An agreed placement fee is known once the deal is signed; affiliate income depends on purchases."),
        ("Do affiliate links need disclosure?", "Yes. Affiliate relationships should be disclosed, as should paid placements."),
        ("How do I pitch a placement to a brand?", "Send a placed example from your own video, your average views, audience details and your proposed fee."),
    ],
    ["/tools/creator-rate-calculator/", "/blog/attribution-for-product-placement/", "/compare/background-ads-vs-midroll-sponsors/"],
)

compare(
    "/compare/passive-creator-monetization-options/", "Passive creator monetization options",
    "Passive Creator Monetization Options Compared",
    "Compare passive and recurring creator income options: background brand slots, platform ad revenue, affiliate links, memberships and digital products.",
    "Passive and recurring creator monetization options compared",
    "See how background brand slots sit alongside ad revenue, affiliate links, memberships and digital products.",
    "Passive or recurring creator monetization means income that continues after a video is published or repeats on a schedule, such as ad revenue, affiliate commissions, memberships or ongoing background brand slots.",
    [
        ("Comparison of options",
         table(["Option", "How it earns", "Effort after setup", "Depends on"], [
             ["Background brand slots", "A recurring fee for a sponsor's product or logo in your set", "Low once the slot and deal are agreed", "Brand deals and publishing schedule"],
             ["Platform ad revenue", "A share of ads shown on your videos", "Low", "Platform eligibility, views and advertiser demand"],
             ["Affiliate links", "Commission on tracked sales", "Low, plus link maintenance", "Viewer purchases and programme terms"],
             ["Memberships and subscriptions", "Recurring payments from fans", "Ongoing perks and community work", "Fan support"],
             ["Digital products", "Sales of templates, presets, courses or guides", "Support and updates", "Audience demand"],
         ])),
        ("Where background slots fit",
         "<p>Background slots add sponsor income without adding a separate segment to each video. Because the slot is part of your set, it can be included in a monthly package and renewed. It also stacks with other options: a video can earn platform ad revenue, carry an affiliate link and include a background slot.</p>"),
        ("Build a mix that suits your channel",
         "<ul><li>Start with the options your platform already offers.</li>"
         "<li>Add affiliate links for products you already recommend.</li>"
         "<li>Offer one or two background slots to brands that fit your content.</li>"
         "<li>Review results monthly and keep what works for your audience.</li></ul>"),
        ("Estimate background slot income",
         "<p>Use the " + A("/tools/sponsorship-calculator/", "sponsorship calculator") + " to estimate a monthly background package from your average views and CPM assumption, then present your slots with the "
         + A("/tools/media-kit-generator/", "media kit generator") + ". See also " + A("/compare/product-placement-vs-affiliate-links/", "product placement vs affiliate links") + ".</p>" + TOOLLINKS),
    ],
    [
        ("What are passive ways for creators to earn?", "Common options include platform ad revenue, affiliate links, memberships, digital products and recurring background brand slots."),
        ("Are background brand slots passive?", "They are recurring rather than fully passive: once a slot and deal are agreed, the placement appears in videos filmed in your usual set."),
        ("Can background slots be combined with ad revenue?", "Yes. A video can earn platform ad revenue and include a sponsor's background slot."),
        ("How do I estimate income from a background slot?", "Start from your average views, your CPM assumption and the number of videos in the package. The sponsorship calculator shows a low, mid and high range."),
        ("Which option should a new creator start with?", "Start with options your platform offers, then add affiliate links and background slots as your publishing schedule becomes consistent."),
    ],
    ["/tools/sponsorship-calculator/", "/compare/product-placement-vs-affiliate-links/", "/for-creators/"],
)


# ------------------------------------------------------------------ tool markup
PLATFORMS = [("youtube", "YouTube"), ("tiktok", "TikTok"), ("instagram", "Instagram Reels"),
             ("twitch", "Twitch / Kick stream"), ("podcast", "Video podcast"), ("newsletter", "Newsletter")]

CALC_NICHES = [("tech", "Tech"), ("finance", "Finance"), ("gaming", "Gaming"), ("fitness", "Fitness"), ("beauty", "Beauty"),
               ("travel", "Travel"), ("cooking", "Cooking"), ("food", "Food"), ("education", "Education"), ("automotive", "Automotive"),
               ("lifestyle", "Lifestyle"), ("fashion", "Fashion"), ("business", "Business"), ("health", "Health"), ("comedy", "Comedy"),
               ("true-crime", "True crime"), ("irl", "IRL / just chatting"), ("marketing", "Marketing"), ("ai", "AI")]


def opts(pairs, blank=None):
    o = [f'<option value="">{e(blank)}</option>'] if blank else []
    return "".join(o + [f'<option value="{v}">{e(t)}</option>' for v, t in pairs])


SPONSOR_BODY = """        <section class="lp-calc" aria-labelledby="calc-h">
          <h2 id="calc-h">Estimate your sponsorship and background slot rates</h2>
          <div class="tg-presets tg-noprint" aria-label="Example presets">
            <span class="tg-presets-label">Try an example:</span>
            <button type="button" class="tg-preset" data-preset="tech">50k Tech YouTuber</button>
            <button type="button" class="tg-preset" data-preset="tiktok">200k TikTok Lifestyle</button>
            <button type="button" class="tg-preset" data-preset="stream">1,500-Avg-Viewer Streamer</button>
            <button type="button" class="tg-preset" data-preset="podcast">25k Video Podcast</button>
          </div>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields">
              <label>Platform
                <select id="sc-platform">""" + opts(PLATFORMS) + """</select>
              </label>
              <label>Niche <span class="tg-note" style="font-weight:400">optional</span>
                <select id="sc-niche">""" + opts(CALC_NICHES, "Choose a niche") + """</select>
              </label>
              <label>Your channel name or handle <span class="tg-note" style="font-weight:400">optional, shown on the rate card</span>
                <input id="sc-handle" type="text" placeholder="e.g. @desksetupweekly" maxlength="60" />
              </label>
              <label>Currency
                <select id="sc-cur"><option value="USD">USD ($)</option><option value="GBP">GBP (£)</option><option value="EUR">EUR (€)</option></select>
              </label>
              <label><span id="sc-views-label">Average views per video</span>
                <input id="sc-views" type="number" inputmode="numeric" min="0" step="any" placeholder="e.g. 20000" />
              </label>
              <label>Engagement rate (%) <span class="tg-note" style="font-weight:400">optional</span>
                <input id="sc-eng" type="number" inputmode="decimal" min="0" max="100" step="any" placeholder="e.g. 4.5" />
              </label>
              <label>CPM assumption (price per 1,000 views)
                <input id="sc-cpm" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 20" />
              </label>
              <label>Number of background placements per video
                <input id="sc-slots" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 1" />
              </label>
              <label>Value of one background slot (% of a mid-roll sponsor segment)
                <input id="sc-share" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 35" />
              </label>
              <label><span id="sc-pkg-label">Videos in the recurring package</span>
                <input id="sc-pkg" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 8" />
              </label>
              <div class="tg-actions tg-noprint">
                <button type="button" class="tg-btn" id="sc-png">Download rate card (PNG)</button>
                <button type="button" class="tg-btn tg-ghost" id="sc-share-btn">Copy shareable rate card link</button>
                <button type="button" class="lp-reset" id="sc-reset">Clear</button>
              </div>
              <p class="tg-status" id="sc-status" role="status"></p>
            </div>
            <div class="lp-out" aria-live="polite">
              <p class="tg-out-title">Standard mid-roll sponsor segment, per video</p>
              <div class="tg-band">
                <div><span>Low</span><strong id="sc-m-low">–</strong></div>
                <div><span>Mid</span><strong id="sc-m-mid">–</strong></div>
                <div><span>High</span><strong id="sc-m-high">–</strong></div>
              </div>
              <p class="tg-out-title">Background billboard slots, per video</p>
              <div class="tg-band">
                <div><span>Low</span><strong id="sc-b-low">–</strong></div>
                <div><span>Mid</span><strong id="sc-b-mid">–</strong></div>
                <div><span>High</span><strong id="sc-b-high">–</strong></div>
              </div>
              <p class="tg-out-title">Recurring background package</p>
              <div class="tg-band">
                <div><span>Low</span><strong id="sc-p-low">–</strong></div>
                <div><span>Mid</span><strong id="sc-p-mid">–</strong></div>
                <div><span>High</span><strong id="sc-p-high">–</strong></div>
              </div>
              <p class="lp-msg" id="sc-msg">Enter your average views and a CPM assumption to see estimates.</p>
              <p class="tg-note">Estimates are editable benchmarks calculated only from the views, CPM and percentages you enter. They are not market rates or quotes.</p>
              <p class="tg-made">Made with billboardslots.com</p>
            </div>
          </div>
        </section>
        <section class="article-body lp-body">
          <h2>How the estimate is calculated</h2>
          <ul>
            <li><strong>Mid-roll mid estimate</strong> = average views ÷ 1,000 × your CPM assumption.</li>
            <li><strong>Low and high</strong> = the mid estimate × 0.75 and × 1.25, a simple range around your own benchmark.</li>
            <li><strong>Engagement adjustment</strong> (optional) = mid estimate × (1 + (engagement rate − 3) ÷ 20), kept between × 0.8 and × 1.3. Leave engagement empty to skip it.</li>
            <li><strong>Background slots per video</strong> = adjusted mid-roll estimate × slot value % × number of background placements.</li>
            <li><strong>Recurring background package</strong> = background slots per video × videos (or streams, or episodes) in the package.</li>
          </ul>
          <p>Change any assumption to match how you price. What shapes a fee in general is covered in """ + A("/blog/creator-rates-pricing-product-placement/", "creator rates and pricing for product placement") + """, and you can turn the mid estimate into a full quote with the """ + A("/tools/creator-rate-calculator/", "creator rate calculator") + """.</p>
          <h2>Preset examples</h2>
          <p>The preset buttons fill in example inputs so you can see how the calculator works. They are illustrations, not benchmarks for those channel sizes.</p>
        </section>
        <script>
        (function () {
          var $ = function (id) { return document.getElementById(id); };
          var ids = { platform: 'sc-platform', niche: 'sc-niche', handle: 'sc-handle', views: 'sc-views', eng: 'sc-eng', cpm: 'sc-cpm', slots: 'sc-slots', share: 'sc-share', pkg: 'sc-pkg', cur: 'sc-cur' };
          var presets = {
            tech: { platform: 'youtube', views: 15000, eng: 4.5, cpm: 22, slots: 1, share: 35, pkg: 8 },
            tiktok: { platform: 'tiktok', views: 60000, eng: 6, cpm: 10, slots: 1, share: 30, pkg: 12 },
            stream: { platform: 'twitch', views: 1500, eng: '', cpm: 15, slots: 2, share: 25, pkg: 20 },
            podcast: { platform: 'podcast', views: 25000, eng: 3.5, cpm: 25, slots: 1, share: 40, pkg: 4 }
          };
          function num(k) { var v = $(ids[k]).value.trim(); if (v === '') return null; var n = Number(v); return isFinite(n) ? n : NaN; }
          function fmt(n) { return new Intl.NumberFormat('en-US', { style: 'currency', currency: $('sc-cur').value, maximumFractionDigits: 0 }).format(n); }
          function labels() {
            var p = $('sc-platform').value;
            $('sc-views-label').textContent = p === 'twitch' ? 'Average concurrent viewers per stream' : (p === 'podcast' ? 'Average views or downloads per episode' : (p === 'newsletter' ? 'Average opens per issue' : 'Average views per video'));
            $('sc-pkg-label').textContent = p === 'twitch' ? 'Streams in the recurring package' : (p === 'podcast' ? 'Episodes in the recurring package' : (p === 'newsletter' ? 'Issues in the recurring package' : 'Videos in the recurring package'));
          }
          function band(prefix, mid) {
            $(prefix + '-low').textContent = mid === null ? '–' : fmt(mid * 0.75);
            $(prefix + '-mid').textContent = mid === null ? '–' : fmt(mid);
            $(prefix + '-high').textContent = mid === null ? '–' : fmt(mid * 1.25);
          }
          function calc() {
            labels();
            var views = num('views'), cpm = num('cpm'), eng = num('eng'), slots = num('slots'), share = num('share'), pkg = num('pkg');
            var msg = $('sc-msg');
            var bad = [views, cpm, eng, slots, share, pkg].some(function (x) { return x !== null && (isNaN(x) || x < 0); });
            var mid = null, bg = null, pk = null;
            if (bad) { msg.textContent = 'Please enter positive numbers only.'; }
            else if (views === null || cpm === null) { msg.textContent = 'Enter your average views and a CPM assumption to see estimates.'; }
            else {
              mid = views / 1000 * cpm;
              if (eng !== null) { mid *= Math.min(1.3, Math.max(0.8, 1 + (eng - 3) / 20)); }
              var s = slots === null ? 1 : slots;
              if (share !== null) bg = mid * share / 100 * s;
              if (bg !== null && pkg !== null) pk = bg * pkg;
              msg.textContent = share === null ? 'Add a slot value % to estimate background slots.' : (pkg === null ? 'Add the package size to estimate a recurring package.' : '');
            }
            band('sc-m', mid); band('sc-b', bg); band('sc-p', pk);
            writeUrl();
          }
          function writeUrl() {
            var q = new URLSearchParams();
            Object.keys(ids).forEach(function (k) { var v = $(ids[k]).value; if (v !== '' && !(k === 'cur' && v === 'USD') && !(k === 'platform' && v === 'youtube')) q.set(k, v); });
            var s = q.toString();
            history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
          }
          function readUrl() {
            var q = new URLSearchParams(location.search);
            Object.keys(ids).forEach(function (k) { if (q.has(k)) { var el = $(ids[k]); var v = q.get(k); if (el.tagName === 'SELECT') { if ([].some.call(el.options, function (o) { return o.value === v; })) el.value = v; } else if (el.type === 'number') { if (v.trim() !== '' && isFinite(Number(v))) el.value = v; } else el.value = v; } });
          }
          function bandText(prefix) { return ['low', 'mid', 'high'].map(function (b) { return $(prefix + '-' + b).textContent; }); }
          function drawRateCard() {
            var W = 1200, H = 760, c = document.createElement('canvas'); c.width = W; c.height = H;
            var x = c.getContext('2d');
            x.fillStyle = '#ffffff'; x.fillRect(0, 0, W, H);
            var g = x.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#8e2fe3'); g.addColorStop(1, '#e0219a');
            x.fillStyle = g; x.fillRect(0, 0, W, 190);
            var h = $('sc-handle').value.trim(); if (h && h[0] !== '@' && h.indexOf(' ') < 0) h = '@' + h;
            x.fillStyle = '#ffffff'; x.font = '600 58px Fredoka, Inter, sans-serif';
            x.fillText(h || 'Sponsorship rate card', 60, 100, W - 120);
            var ps = $('sc-platform'), ns = $('sc-niche');
            var sub = [ps.options[ps.selectedIndex].text, ns.value ? ns.options[ns.selectedIndex].text : ''].filter(Boolean).join('  ·  ');
            x.font = '500 30px Inter, sans-serif'; x.fillText((h ? 'Sponsorship rate card  ·  ' : '') + sub, 60, 150, W - 120);
            var rows = [['Standard sponsor segment, per video', 'sc-m'], ['Background billboard slots, per video', 'sc-b'], ['Recurring background package', 'sc-p']];
            var p = ps.value;
            if (p === 'twitch') rows[0][0] = 'Standard sponsor segment, per stream';
            if (p === 'podcast') { rows[0][0] = 'Standard sponsor read, per episode'; rows[1][0] = 'Background billboard slots, per episode'; }
            if (p === 'newsletter') { rows[0][0] = 'Standard sponsored placement, per issue'; rows[1][0] = 'Background billboard slots, per issue'; }
            var cols = [560, 770, 980];
            x.fillStyle = '#4a3d5c'; x.font = '600 24px Inter, sans-serif';
            ['Low', 'Mid', 'High'].forEach(function (t, i) { x.fillText(t, cols[i], 250); });
            rows.forEach(function (r, i) {
              var y = 300 + i * 130;
              x.fillStyle = '#faf6fc'; x.fillRect(40, y - 44, W - 80, 110);
              x.fillStyle = '#1d1428'; x.font = '600 26px Inter, sans-serif'; x.fillText(r[0], 60, y + 20, 480);
              var vals = bandText(r[1]);
              vals.forEach(function (v, j) { x.fillStyle = j === 1 ? '#6d1fc0' : '#1d1428'; x.font = (j === 1 ? '700 ' : '600 ') + '34px Inter, sans-serif'; x.fillText(v, cols[j], y + 22); });
            });
            x.fillStyle = '#4a3d5c'; x.font = '400 20px Inter, sans-serif';
            x.fillText('Estimates calculated from the views, CPM and percentages entered. Not market rates or quotes.', 60, 690);
            x.fillStyle = '#6d1fc0'; x.font = '600 22px Inter, sans-serif'; x.fillText('Made with billboardslots.com', 60, 728);
            return c;
          }
          function download(c, name, done) {
            c.toBlob(function (b) {
              if (!b) { $('sc-status').textContent = 'Could not create the PNG.'; return; }
              var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = name;
              document.body.appendChild(a); a.click(); document.body.removeChild(a);
              setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
              done();
            }, 'image/png');
          }
          $('sc-png').addEventListener('click', function () {
            var go = function () { try { download(drawRateCard(), 'sponsorship-rate-card.png', function () { $('sc-status').textContent = 'Rate card PNG downloaded.'; }); } catch (err) { $('sc-status').textContent = 'Could not create the PNG.'; } };
            if (document.fonts && document.fonts.ready) { document.fonts.ready.then(go, go); } else go();
          });
          Object.keys(ids).forEach(function (k) { $(ids[k]).addEventListener('input', calc); $(ids[k]).addEventListener('change', calc); });
          document.querySelectorAll('.tg-preset').forEach(function (b) {
            b.addEventListener('click', function () {
              var p = presets[b.getAttribute('data-preset')];
              Object.keys(p).forEach(function (k) { $(ids[k]).value = p[k]; });
              calc();
            });
          });
          $('sc-reset').addEventListener('click', function () { ['views', 'eng', 'cpm', 'slots', 'share', 'pkg'].forEach(function (k) { $(ids[k]).value = ''; }); calc(); });
          $('sc-share-btn').addEventListener('click', function () {
            var url = location.href;
            var done = function () { $('sc-status').textContent = 'Shareable rate card link copied.'; };
            if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(url).then(done, function () { window.prompt('Copy this link', url); }); }
            else { window.prompt('Copy this link', url); }
          });
          readUrl();
          calc();
        })();
        </script>
"""

SLOTS = [("desk", "Desk"), ("shelf", "Shelf"), ("wall", "Wall frame"), ("monitor", "Monitor / banner")]

MEDIAKIT_BODY = """        <section class="lp-calc" aria-labelledby="mk-h">
          <h2 id="mk-h">Build your media kit card</h2>
          <div class="tg-presets tg-noprint">
            <span class="tg-presets-label">Try an example:</span>
            <button type="button" class="tg-preset" id="mk-example">Example: desk-setup tech channel</button>
          </div>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields tg-noprint">
              <label>Channel or creator name
                <input id="mk-name" type="text" placeholder="e.g. Desk Setup Weekly" maxlength="80" />
              </label>
              <label>Handle
                <input id="mk-handle" type="text" placeholder="e.g. @desksetupweekly" maxlength="60" />
              </label>
              <label>Main platform
                <select id="mk-platform">""" + opts(PLATFORMS + [("other", "Other")], "Choose a platform") + """</select>
              </label>
              <label>Average views per video
                <input id="mk-views" type="number" inputmode="numeric" min="0" step="any" placeholder="e.g. 18000" />
              </label>
              <label>Niche
                <input id="mk-niche" type="text" placeholder="e.g. Tech reviews and desk setups" maxlength="80" />
              </label>
              <label>Main audience region
                <input id="mk-region" type="text" placeholder="e.g. United Kingdom and United States" maxlength="80" />
              </label>
              <fieldset class="tg-checks">
                <legend>Available background slots</legend>
                """ + "\n                ".join(f'<label><input type="checkbox" class="mk-slot" value="{t}" /> {t}</label>' for _, t in SLOTS) + """
              </fieldset>
              <label>Contact for brands (optional)
                <input id="mk-contact" type="text" placeholder="e.g. partnerships@example.com" maxlength="100" />
              </label>
              <div class="tg-actions">
                <button type="button" class="tg-btn" id="mk-copy-text">Copy as text</button>
                <button type="button" class="tg-btn tg-ghost" id="mk-copy-md">Copy as Markdown</button>
                <button type="button" class="tg-btn" id="mk-png">Download PNG</button>
                <button type="button" class="tg-btn tg-ghost" id="mk-print">Print / Save PDF</button>
                <button type="button" class="tg-btn tg-ghost" id="mk-share">Copy shareable link</button>
                <button type="button" class="lp-reset" id="mk-reset">Clear</button>
              </div>
              <p class="tg-status" id="mk-status" role="status"></p>
            </div>
            <div>
              <div class="tg-mk" id="mk-card" aria-live="polite">
                <div class="tg-mk-top">
                  <h3 id="mk-o-name">Your channel name</h3>
                  <p id="mk-o-handle">@yourhandle · Platform</p>
                </div>
                <div class="tg-mk-body">
                  <dl class="tg-mk-grid">
                    <div><dt>Average views</dt><dd id="mk-o-views">–</dd></div>
                    <div><dt>Niche</dt><dd id="mk-o-niche">–</dd></div>
                    <div><dt>Audience region</dt><dd id="mk-o-region">–</dd></div>
                    <div><dt>Brand contact</dt><dd id="mk-o-contact">–</dd></div>
                  </dl>
                  <strong>Background billboard slots available</strong>
                  <ul class="tg-slot-list" id="mk-o-slots"><li>Select your slots</li></ul>
                  <p class="tg-mk-foot">Background slots place a sponsor's product or logo in the scene of videos already filmed in this setup.</p>
                  <p class="tg-made">Made with billboardslots.com</p>
                </div>
              </div>
            </div>
          </div>
        </section>
        <section class="article-body lp-body tg-noprint">
          <h2>What to include in a creator media kit</h2>
          <ul>
            <li><strong>Who you are:</strong> channel name, handle and main platform.</li>
            <li><strong>Who watches:</strong> average views, niche and main audience region.</li>
            <li><strong>What you offer:</strong> the background slots available in your setup, such as a desk, shelf, wall frame or monitor banner.</li>
            <li><strong>How to reach you:</strong> a contact address for brand partnerships.</li>
          </ul>
          <p>Only enter figures you can support from your own analytics. Pair the card with a placed example made with Billboard Slots and a fee from the """ + A("/tools/sponsorship-calculator/", "sponsorship calculator") + """.</p>
        </section>
        <script>
        (function () {
          var $ = function (id) { return document.getElementById(id); };
          var fields = ['mk-name', 'mk-handle', 'mk-platform', 'mk-views', 'mk-niche', 'mk-region', 'mk-contact'];
          function slots() { return [].filter.call(document.querySelectorAll('.mk-slot'), function (c) { return c.checked; }).map(function (c) { return c.value; }); }
          function platName() { var s = $('mk-platform'); return s.value ? s.options[s.selectedIndex].text : ''; }
          function viewsText() { var v = $('mk-views').value.trim(); if (!v) return '–'; var n = Number(v); return isFinite(n) ? new Intl.NumberFormat('en-US').format(n) : v; }
          function render() {
            $('mk-o-name').textContent = $('mk-name').value.trim() || 'Your channel name';
            var h = $('mk-handle').value.trim(); if (h && h[0] !== '@') h = '@' + h;
            $('mk-o-handle').textContent = (h || '@yourhandle') + ' · ' + (platName() || 'Platform');
            $('mk-o-views').textContent = viewsText();
            $('mk-o-niche').textContent = $('mk-niche').value.trim() || '–';
            $('mk-o-region').textContent = $('mk-region').value.trim() || '–';
            $('mk-o-contact').textContent = $('mk-contact').value.trim() || '–';
            var ul = $('mk-o-slots'); ul.innerHTML = '';
            var s = slots(); (s.length ? s : ['Select your slots']).forEach(function (t) { var li = document.createElement('li'); li.textContent = t; ul.appendChild(li); });
          }
          function data() {
            var h = $('mk-handle').value.trim(); if (h && h[0] !== '@') h = '@' + h;
            return { name: $('mk-name').value.trim(), handle: h, platform: platName(), views: $('mk-views').value.trim() ? viewsText() : '',
                     niche: $('mk-niche').value.trim(), region: $('mk-region').value.trim(), contact: $('mk-contact').value.trim(), slots: slots() };
          }
          function asText(d) {
            var l = ['MEDIA KIT: ' + (d.name || 'Creator')];
            if (d.handle || d.platform) l.push([d.handle, d.platform].filter(Boolean).join(' · '));
            if (d.views) l.push('Average views per video: ' + d.views);
            if (d.niche) l.push('Niche: ' + d.niche);
            if (d.region) l.push('Main audience region: ' + d.region);
            l.push('Background billboard slots available: ' + (d.slots.length ? d.slots.join(', ') : 'On request'));
            if (d.contact) l.push('Brand contact: ' + d.contact);
            return l.join('\\n');
          }
          function asMd(d) {
            var l = ['# ' + (d.name || 'Creator') + ' — Media Kit', ''];
            if (d.handle || d.platform) l.push('**' + [d.handle, d.platform].filter(Boolean).join(' · ') + '**', '');
            if (d.views) l.push('- **Average views per video:** ' + d.views);
            if (d.niche) l.push('- **Niche:** ' + d.niche);
            if (d.region) l.push('- **Main audience region:** ' + d.region);
            l.push('- **Background billboard slots available:** ' + (d.slots.length ? d.slots.join(', ') : 'On request'));
            if (d.contact) l.push('- **Brand contact:** ' + d.contact);
            return l.join('\\n');
          }
          function copy(text, label) {
            var done = function () { $('mk-status').textContent = label + ' copied.'; };
            if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy', text); }); }
            else { window.prompt('Copy', text); }
          }
          fields.forEach(function (id) { $(id).addEventListener('input', render); $(id).addEventListener('change', render); });
          document.querySelectorAll('.mk-slot').forEach(function (c) { c.addEventListener('change', render); });
          $('mk-example').addEventListener('click', function () {
            $('mk-name').value = 'Desk Setup Weekly'; $('mk-handle').value = '@desksetupweekly'; $('mk-platform').value = 'youtube';
            $('mk-views').value = '18000'; $('mk-niche').value = 'Tech reviews and desk setups'; $('mk-region').value = 'United Kingdom and United States';
            $('mk-contact').value = '';
            document.querySelectorAll('.mk-slot').forEach(function (c) { c.checked = c.value !== 'Monitor / banner'; });
            render();
          });
          $('mk-reset').addEventListener('click', function () { fields.forEach(function (id) { $(id).value = ''; }); document.querySelectorAll('.mk-slot').forEach(function (c) { c.checked = false; }); render(); });
          $('mk-copy-text').addEventListener('click', function () { copy(asText(data()), 'Media kit text'); });
          $('mk-copy-md').addEventListener('click', function () { copy(asMd(data()), 'Media kit Markdown'); });
          $('mk-print').addEventListener('click', function () { window.print(); });
          var shareKeys = { name: 'mk-name', handle: 'mk-handle', platform: 'mk-platform', views: 'mk-views', niche: 'mk-niche', region: 'mk-region' };
          function shareUrl() {
            var q = new URLSearchParams();
            Object.keys(shareKeys).forEach(function (k) { var v = $(shareKeys[k]).value.trim(); if (v !== '') q.set(k, v); });
            var sl = slots(); if (sl.length) q.set('slots', sl.join('|'));
            var s = q.toString();
            return location.origin + location.pathname + (s ? '?' + s : '');
          }
          function readUrl() {
            var q = new URLSearchParams(location.search);
            Object.keys(shareKeys).forEach(function (k) {
              if (!q.has(k)) return; var el = $(shareKeys[k]), v = q.get(k);
              if (el.tagName === 'SELECT') { if ([].some.call(el.options, function (o) { return o.value === v; })) el.value = v; }
              else if (el.type === 'number') { if (v.trim() !== '' && isFinite(Number(v))) el.value = v; }
              else el.value = v;
            });
            if (q.has('slots')) { var want = q.get('slots').split('|'); document.querySelectorAll('.mk-slot').forEach(function (c) { c.checked = want.indexOf(c.value) >= 0; }); }
          }
          $('mk-share').addEventListener('click', function () {
            var url = shareUrl();
            var done = function () { $('mk-status').textContent = 'Shareable link copied.'; };
            if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(url).then(done, function () { window.prompt('Copy this link', url); }); }
            else { window.prompt('Copy this link', url); }
          });
          function wrap(x, text, maxW) {
            var words = String(text).split(/\s+/), lines = [], cur = '';
            words.forEach(function (w) { var t = cur ? cur + ' ' + w : w; if (x.measureText(t).width > maxW && cur) { lines.push(cur); cur = w; } else cur = t; });
            if (cur) lines.push(cur);
            return lines;
          }
          function drawKit() {
            var d = data();
            var W = 1200, x0 = document.createElement('canvas').getContext('2d');
            var cells = [['Average views', d.views || '–'], ['Niche', d.niche || '–'], ['Audience region', d.region || '–'], ['Brand contact', d.contact || '–']];
            x0.font = '700 30px Inter, sans-serif';
            var cellLines = cells.map(function (c) { return wrap(x0, c[1], 470).slice(0, 3); });
            var rowH = [0, 1].map(function (r) { return 70 + 38 * Math.max(cellLines[r * 2].length, cellLines[r * 2 + 1].length); });
            var sl = d.slots.length ? d.slots : ['On request'];
            var H = 250 + rowH[0] + rowH[1] + 40 + 60 + 70 + 120;
            var c = document.createElement('canvas'); c.width = W; c.height = H; var x = c.getContext('2d');
            x.fillStyle = '#ffffff'; x.fillRect(0, 0, W, H);
            var g = x.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#8e2fe3'); g.addColorStop(1, '#e0219a');
            x.fillStyle = g; x.fillRect(0, 0, W, 210);
            x.fillStyle = '#ffffff'; x.font = '600 60px Fredoka, Inter, sans-serif'; x.fillText(d.name || 'Your channel name', 60, 105, W - 120);
            x.font = '500 30px Inter, sans-serif'; x.fillText((d.handle || '@yourhandle') + '  ·  ' + (d.platform || 'Platform'), 60, 160, W - 120);
            var y = 250;
            for (var r = 0; r < 2; r++) {
              for (var k = 0; k < 2; k++) {
                var i = r * 2 + k, cx = 60 + k * 550;
                x.strokeStyle = '#e6ddef'; x.lineWidth = 2; x.strokeRect(cx, y, 530, rowH[r] - 16);
                x.fillStyle = '#4a3d5c'; x.font = '400 22px Inter, sans-serif'; x.fillText(cells[i][0], cx + 20, y + 34);
                x.fillStyle = '#1d1428'; x.font = '700 30px Inter, sans-serif';
                cellLines[i].forEach(function (ln, j) { x.fillText(ln, cx + 20, y + 74 + j * 38, 490); });
              }
              y += rowH[r];
            }
            y += 30;
            x.fillStyle = '#1d1428'; x.font = '700 28px Inter, sans-serif'; x.fillText('Background billboard slots available', 60, y);
            y += 26;
            var px = 60;
            sl.forEach(function (t) {
              x.font = '600 24px Inter, sans-serif'; var w = x.measureText(t).width + 40;
              if (px + w > W - 60) { px = 60; y += 60; }
              x.fillStyle = '#f3fbd6'; x.fillRect(px, y, w, 48); x.strokeStyle = '#c9f23a'; x.lineWidth = 2; x.strokeRect(px, y, w, 48);
              x.fillStyle = '#1d1428'; x.fillText(t, px + 20, y + 32);
              px += w + 14;
            });
            y += 100;
            x.fillStyle = '#4a3d5c'; x.font = '400 22px Inter, sans-serif';
            x.fillText('Background slots place a sponsor\\'s product or logo in the scene of videos already filmed in this setup.', 60, y, W - 120);
            x.fillStyle = '#6d1fc0'; x.font = '600 24px Inter, sans-serif'; x.fillText('Made with billboardslots.com', 60, H - 40);
            x.strokeStyle = '#8e2fe3'; x.lineWidth = 6; x.strokeRect(3, 3, W - 6, H - 6);
            return c;
          }
          $('mk-png').addEventListener('click', function () {
            var go = function () {
              try {
                drawKit().toBlob(function (b) {
                  if (!b) { $('mk-status').textContent = 'Could not create the PNG.'; return; }
                  var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'media-kit.png';
                  document.body.appendChild(a); a.click(); document.body.removeChild(a);
                  setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
                  $('mk-status').textContent = 'Media kit PNG downloaded.';
                }, 'image/png');
              } catch (err) { $('mk-status').textContent = 'Could not create the PNG.'; }
            };
            if (document.fonts && document.fonts.ready) { document.fonts.ready.then(go, go); } else go();
          });
          readUrl();
          render();
        })();
        </script>
"""

NICHES_OPTS = [("tech", "Tech"), ("gaming", "Gaming"), ("lifestyle", "Lifestyle"), ("beauty", "Beauty"), ("fitness", "Fitness"),
               ("food", "Food and cooking"), ("finance", "Finance"), ("education", "Education"), ("podcast", "Podcast / interviews")]
TIERS = [("nano", "Under 10k followers"), ("micro", "10k–50k followers"), ("mid", "50k–250k followers"),
         ("macro", "250k–1M followers"), ("mega", "Over 1M followers")]

PITCH_BODY = """        <section class="lp-calc" aria-labelledby="pg-h">
          <h2 id="pg-h">Generate your pitch emails</h2>
          <div class="tg-presets tg-noprint">
            <span class="tg-presets-label">Try an example:</span>
            <button type="button" class="tg-preset" data-preset="tech">50k Tech YouTuber</button>
            <button type="button" class="tg-preset" data-preset="tiktok">200k TikTok Lifestyle</button>
            <button type="button" class="tg-preset" data-preset="stream">Gaming streamer</button>
            <button type="button" class="tg-preset" data-preset="podcast">Video podcast</button>
          </div>
          <div class="lp-fields tg-fields" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px">
            <label>Platform
              <select id="pg-platform">""" + opts(PLATFORMS, "Choose a platform") + """</select>
            </label>
            <label>Niche
              <select id="pg-niche">""" + opts(NICHES_OPTS, "Choose a niche") + """</select>
            </label>
            <label>Channel size
              <select id="pg-tier">""" + opts(TIERS, "Choose a channel size") + """</select>
            </label>
            <label>Your channel name (optional)
              <input id="pg-channel" type="text" placeholder="e.g. Desk Setup Weekly" maxlength="80" />
            </label>
            <label>Brand name (optional)
              <input id="pg-brand" type="text" placeholder="e.g. the brand you are pitching" maxlength="80" />
            </label>
            <label>Your name (optional)
              <input id="pg-sender" type="text" placeholder="e.g. Alex" maxlength="60" />
            </label>
          </div>
        </section>
        <section aria-live="polite" id="pg-out">
          <div class="tg-pitch"><h3>1. Cold pitch</h3><pre id="pg-cold"></pre><button type="button" class="tg-btn" data-copy="pg-cold">Copy cold pitch</button></div>
          <div class="tg-pitch"><h3>2. Recurring monthly background package</h3><pre id="pg-month"></pre><button type="button" class="tg-btn" data-copy="pg-month">Copy monthly package pitch</button></div>
          <div class="tg-pitch"><h3>3. Follow-up</h3><pre id="pg-follow"></pre><button type="button" class="tg-btn" data-copy="pg-follow">Copy follow-up</button></div>
          <div class="tg-actions tg-noprint" aria-label="Pitch actions">
            <button type="button" class="tg-btn" id="pg-copy-pitch">Copy pitch</button>
            <a class="tg-btn tg-ghost tg-linkbtn" id="pg-mailto" href="mailto:">Open in mail app</a>
            <button type="button" class="tg-btn tg-ghost" id="pg-share">Copy shareable template link</button>
          </div>
          <p class="tg-status" id="pg-status" role="status"></p>
        </section>
        <section class="article-body lp-body">
          <h2>Before you send</h2>
          <ul>
            <li>Attach or link a placed example that shows the brand's product in one of your own videos.</li>
            <li>Add your real average views and audience region; the drafts leave brackets where your figures go.</li>
            <li>Estimate a fee range with the """ + A("/tools/sponsorship-calculator/", "sponsorship calculator") + """ and attach your """ + A("/tools/media-kit-generator/", "media kit card") + """.</li>
            <li>Agree disclosure and usage rights before publishing.</li>
          </ul>
        </section>
        <script>
        (function () {
          var $ = function (id) { return document.getElementById(id); };
          var plat = { youtube: 'YouTube', tiktok: 'TikTok', instagram: 'Instagram Reels', twitch: 'Twitch and Kick streams', podcast: 'my video podcast' };
          var unit = { youtube: 'videos', tiktok: 'videos', instagram: 'Reels', twitch: 'streams', podcast: 'episodes' };
          var nicheWord = { tech: 'tech', gaming: 'gaming', lifestyle: 'lifestyle', beauty: 'beauty', fitness: 'fitness', food: 'food and cooking', finance: 'personal finance', education: 'education', podcast: 'interview' };
          var presets = {
            tech: { platform: 'youtube', niche: 'tech', tier: 'mid' },
            tiktok: { platform: 'tiktok', niche: 'lifestyle', tier: 'mid' },
            stream: { platform: 'twitch', niche: 'gaming', tier: 'micro' },
            podcast: { platform: 'podcast', niche: 'podcast', tier: 'micro' }
          };
          function gen() {
            var p = $('pg-platform').value || 'youtube';
            var n = nicheWord[$('pg-niche').value] || 'creator';
            var tierSel = $('pg-tier'); var tier = tierSel.value ? tierSel.options[tierSel.selectedIndex].text.toLowerCase() : '';
            var ch = $('pg-channel').value.trim() || '[your channel name]';
            var brand = $('pg-brand').value.trim() || '[brand name]';
            var me = $('pg-sender').value.trim() || '[your name]';
            var P = plat[p], U = unit[p];
            var size = tier ? ' (' + tier + ')' : '';
            $('pg-cold').textContent = 'Subject: ' + brand + ' in the background of ' + ch + '\\n\\n'
              + 'Hi ' + brand + ' team,\\n\\n'
              + 'I make ' + n + ' content on ' + P + ' as ' + ch + size + '. I would like to offer ' + brand + ' a background billboard slot: your product placed naturally on the desk, shelf or wall of my usual set, visible while viewers watch the content itself.\\n\\n'
              + 'I have attached an example showing how ' + brand + ' could look in one of my recent ' + U + ', made from footage I had already filmed. My recent ' + U + ' average [average views] views, and most of my audience is in [audience region].\\n\\n'
              + 'Would you be open to a short call to discuss a placement and pricing?\\n\\n'
              + 'Best regards,\\n' + me;
            $('pg-month').textContent = 'Subject: Monthly background placement package for ' + brand + '\\n\\n'
              + 'Hi ' + brand + ' team,\\n\\n'
              + 'Following up on background placements: I can offer ' + brand + ' a recurring monthly package on ' + ch + '.\\n\\n'
              + '- One background slot (desk, shelf, wall frame or monitor banner) in every ' + U.replace(/s$/, '') + ' I publish on ' + P + ' during the month\\n'
              + '- The same slot carried into clips or highlights I post afterwards\\n'
              + '- A short monthly report with views per ' + U.replace(/s$/, '') + '\\n'
              + '- Clear disclosure of the partnership\\n\\n'
              + 'A monthly package keeps ' + brand + ' visible across my regular schedule rather than in a single upload. Shall I send over the package options and rates?\\n\\n'
              + 'Best regards,\\n' + me;
            $('pg-follow').textContent = 'Subject: Re: ' + brand + ' in the background of ' + ch + '\\n\\n'
              + 'Hi ' + brand + ' team,\\n\\n'
              + 'I wanted to follow up on my note about a background placement for ' + brand + ' on ' + ch + '. I am happy to adjust the slot, the number of ' + U + ' or the package length to suit your plans.\\n\\n'
              + 'If someone else handles creator partnerships, I would be grateful if you could point me in the right direction.\\n\\n'
              + 'Thanks,\\n' + me;
          }
          ['pg-platform', 'pg-niche', 'pg-tier', 'pg-channel', 'pg-brand', 'pg-sender'].forEach(function (id) { $(id).addEventListener('input', gen); $(id).addEventListener('change', gen); });
          document.querySelectorAll('.tg-preset').forEach(function (b) {
            b.addEventListener('click', function () { var x = presets[b.getAttribute('data-preset')]; $('pg-platform').value = x.platform; $('pg-niche').value = x.niche; $('pg-tier').value = x.tier; gen(); });
          });
          document.querySelectorAll('[data-copy]').forEach(function (b) {
            b.addEventListener('click', function () {
              var text = $(b.getAttribute('data-copy')).textContent;
              var done = function () { $('pg-status').textContent = 'Email copied.'; };
              if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy', text); }); }
              else { window.prompt('Copy', text); }
            });
          });
          var pgIds = { platform: 'pg-platform', niche: 'pg-niche', tier: 'pg-tier', channel: 'pg-channel', brand: 'pg-brand', sender: 'pg-sender' };
          function pgUrl() {
            var q = new URLSearchParams();
            Object.keys(pgIds).forEach(function (k) { var v = $(pgIds[k]).value.trim(); if (v !== '') q.set(k, v); });
            var s = q.toString();
            return location.origin + location.pathname + (s ? '?' + s : '');
          }
          function pgRead() {
            var q = new URLSearchParams(location.search);
            Object.keys(pgIds).forEach(function (k) {
              if (!q.has(k)) return; var el = $(pgIds[k]), v = q.get(k);
              if (el.tagName === 'SELECT') { if ([].some.call(el.options, function (o) { return o.value === v; })) el.value = v; } else el.value = v;
            });
          }
          function pgCopy(text, label) {
            var done = function () { $('pg-status').textContent = label; };
            if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, function () { window.prompt('Copy', text); }); }
            else { window.prompt('Copy', text); }
          }
          function splitPitch() {
            var t = $('pg-cold').textContent, i = t.indexOf('\\n\\n');
            var subject = t.slice(0, i).replace(/^Subject:\s*/, '');
            return { subject: subject, body: t.slice(i + 2) };
          }
          function setMailto() { var p = splitPitch(); $('pg-mailto').href = 'mailto:?subject=' + encodeURIComponent(p.subject) + '&body=' + encodeURIComponent(p.body); }
          ['pg-platform', 'pg-niche', 'pg-tier', 'pg-channel', 'pg-brand', 'pg-sender'].forEach(function (id) { $(id).addEventListener('input', setMailto); $(id).addEventListener('change', setMailto); });
          document.querySelectorAll('.tg-preset').forEach(function (b) { b.addEventListener('click', setMailto); });
          $('pg-copy-pitch').addEventListener('click', function () { pgCopy($('pg-cold').textContent, 'Pitch copied.'); });
          $('pg-share').addEventListener('click', function () { pgCopy(pgUrl(), 'Shareable template link copied.'); });
          pgRead();
          gen();
          setMailto();
        })();
        </script>
"""


# ------------------------------------------------------------------ page definitions
TOOLPAGES = [
    dict(path="/tools/", name="Free creator tools", chip="Free tools", kind="hub",
         title="Free Creator Tools: Sponsorship Calculator, Media Kit, Pitch",
         desc="Free tools for creators and influencers: sponsorship and background placement rate calculator, media kit card generator and brand pitch email generator.",
         h1="Free creator tools for sponsorships and background slots",
         deck="Price background billboard slots, build a media kit card and draft brand pitches in minutes.",
         definition="The Billboard Slots free creator tools help YouTubers, TikTokers, Instagram creators, streamers and podcasters estimate sponsorship rates, present their background slots and contact brands.",
         sections=[], body="",
         faq=[
             ("Are these creator tools free?", "Yes. All the tools on this page are free to use and need no account or sign-up."),
             ("Which tool should I start with?", "Start with the sponsorship calculator to estimate a rate range, then build a media kit card and draft your pitch emails."),
             ("Do the calculators set market rates?", "No. They calculate editable benchmark estimates from the views, CPM and percentages you enter."),
             ("Can I share my calculator results?", "Yes. The sponsorship calculator stores your inputs in the page link, and a Copy share link button copies it."),
             ("How do I show a brand its product in my videos?", "Use Billboard Slots to place the brand's product into a video you already made, then send the placed example with your pitch."),
         ],
         related=["/for-creators/", "/tools/creator-rate-calculator/", "/compare/background-ads-vs-midroll-sponsors/"]),
    dict(path="/tools/sponsorship-calculator/", name="Sponsorship calculator", chip="Free tool", kind="tool", app="Creator Sponsorship & Background Placement Rate Calculator",
         title="Creator Sponsorship & Background Placement Calculator",
         desc="Free sponsorship calculator for YouTube, TikTok, Instagram, stream and podcast creators: compare mid-roll sponsor rates with recurring background slots.",
         h1="Creator sponsorship & background placement rate calculator",
         deck="Compare a standard mid-roll sponsor segment with recurring background billboard slots, using your own views and CPM assumptions.",
         definition="This calculator estimates low, mid and high sponsorship fees from the average views, CPM assumption and background slot settings you enter, for standard mid-roll segments and recurring background billboard slots.",
         sections=[], body=SPONSOR_BODY,
         faq=[
             ("How does the sponsorship calculator estimate a rate?", "It multiplies your average views divided by 1,000 by your CPM assumption, then shows a low and high range of 0.75 and 1.25 times that mid estimate."),
             ("What CPM should I enter?", "Your own CPM assumption. CPM means the price per 1,000 views, and it varies by platform, niche and audience, so use a figure you are comfortable quoting."),
             ("How are background billboard slots priced?", "You choose what share of a mid-roll segment one background slot is worth, and the calculator multiplies by the number of placements and the videos, streams or episodes in your package."),
             ("Does engagement rate change the estimate?", "Only if you enter it. The optional adjustment moves the estimate modestly up or down around a 3% engagement rate and is capped."),
             ("Are the results guaranteed rates?", "No. They are editable benchmark estimates based on your inputs, not market rates or quotes."),
         ],
         related=["/tools/", "/tools/creator-rate-calculator/", "/compare/background-ads-vs-midroll-sponsors/"]),
    dict(path="/tools/media-kit-generator/", name="Media kit generator", chip="Free tool", kind="tool", app="Instant Creator Media Kit & Background Slot Card Generator",
         title="Creator Media Kit & Background Slot Card Generator",
         desc="Free media kit generator for creators: enter your channel, platform, average views, niche and background slots to build a card you can copy or save as a PDF.",
         h1="Instant creator media kit & background slot card generator",
         deck="Build a one-page media kit that shows brands your channel, audience and the background slots you offer.",
         definition="A creator media kit is a short overview of a channel, its audience and the sponsorship options it offers. This generator builds one as a card that lists your available background billboard slots.",
         sections=[], body=MEDIAKIT_BODY,
         faq=[
             ("What is a creator media kit?", "A short overview that tells brands who you are, who watches your content and what sponsorship options you offer."),
             ("What are background slots on the card?", "Fixed spots in your filming setup, such as a desk, shelf, wall frame or monitor banner, where a sponsor's product or logo can appear."),
             ("Can I save the media kit as a PDF?", "Yes. Use the Print / save as PDF button and choose Save as PDF in the print dialog."),
             ("Can I paste the media kit into an email?", "Yes. Copy as text gives a plain version for email, and Copy as Markdown gives a formatted version for docs and pages."),
             ("Should I include rates on my media kit?", "You can add them separately. Estimate a range with the sponsorship calculator and share it with brands that ask."),
         ],
         related=["/tools/", "/tools/pitch-email-generator/", "/for-creators/"]),
    dict(path="/tools/pitch-email-generator/", name="Pitch email generator", chip="Free tool", kind="tool", app="Brand Sponsorship & Background Placement Pitch Generator",
         title="Brand Sponsorship & Background Placement Pitch Generator",
         desc="Free pitch generator for creators: draft a cold pitch, a recurring monthly background placement package email and a follow-up for brand sponsorships.",
         h1="Brand sponsorship & background placement pitch generator",
         deck="Choose your platform, niche and channel size to draft three outreach emails you can copy and edit.",
         definition="A sponsorship pitch email introduces a creator to a brand and proposes a partnership. This generator drafts a cold pitch, a monthly background package offer and a follow-up tailored to your platform and niche.",
         sections=[], body=PITCH_BODY,
         faq=[
             ("What emails does the pitch generator create?", "Three: a cold pitch offering a background billboard slot, a recurring monthly background package email and a polite follow-up."),
             ("Do I need to edit the drafts?", "Yes. Replace the bracketed placeholders with your real average views and audience region, and adjust the tone to fit the brand."),
             ("What should I attach to a sponsorship pitch?", "A placed example showing the brand's product in one of your videos, plus your media kit and proposed rates."),
             ("When should I send a follow-up?", "If you have not heard back after a reasonable time, send one short, polite follow-up rather than several."),
             ("Should sponsored placements be disclosed?", "Yes. Agree how the placement will be disclosed and follow the rules in your country and on your platform."),
         ],
         related=["/tools/", "/tools/media-kit-generator/", "/for-creators/"]),
]

# ------------------------------------------------------------------ rendering
HEADER = """    <header class="header">
      <div class="header-inner">
        <a class="brand" href="/">
          <img class="brand-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" />
        </a>
        <nav class="nav" aria-label="Main">
          <a href="/#how">How it works</a>
          <a href="/#features">Features</a>
          <a class="nav-wp" href="/whitepaper/">Whitepaper</a>
          <a href="/tools/">Tools</a>
          <a class="nav-blog" href="/blog/">Blog</a>
          <a class="nav-cta" href="/#try">Try it</a>
        </nav>
      </div>
    </header>
"""

FOOTER_LINKS = [("/#how", "How it works"), ("/#features", "Features"), ("/whitepaper/", "Whitepaper"), ("/blog/", "Blog"),
                ("/for-creators/", "For creators"), ("/for-brands/", "For brands"), ("/platforms/", "Platforms"),
                ("/verticals/", "Niches"), ("/glossary/", "Glossary"), ("/tools/", "Free tools"),
                ("/tools/sponsorship-calculator/", "Sponsorship calculator"), ("/tools/creator-rate-calculator/", "Rate calculator"),
                ("/#try", "Try it")]


def footer():
    links = "\n".join(f'          <a href="{h}">{x}</a>' for h, x in FOOTER_LINKS)
    return f"""    <footer class="footer">
      <div class="footer-inner">
        <a class="brand" href="/">
          <img class="brand-wordmark footer-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" loading="lazy" />
        </a>
        <div class="footer-links">
{links}
        </div>
        <div>AI brand placement for creators and influencers</div>
      </div>
    </footer>
  </body>
</html>
"""


def faq_html(faq):
    items = "\n".join(f'          <details class="lp-faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    return f"""        <section class="lp-faqs" aria-labelledby="faq-h">
          <h2 id="faq-h">Frequently asked questions</h2>
{items}
        </section>
"""


def names():
    d = {"/": "Home", "/tools/": "Free creator tools", "/tools/creator-rate-calculator/": "Rate calculator",
         "/for-creators/": "For creators", "/for-brands/": "For brands", "/blog/": "Blog", "/glossary/": "Glossary",
         "/verticals/tech/": "Tech product placement", "/verticals/gaming/": "Gaming product placement",
         "/verticals/fitness/": "Fitness product placement", "/verticals/food/": "Food product placement",
         "/platforms/youtube/": "YouTube product placement", "/platforms/twitch/": "Twitch product placement",
         "/platforms/instagram/": "Instagram product placement", "/platforms/tiktok/": "TikTok product placement",
         "/blog/disclosure-rules-for-product-placement/": "Disclosure rules for product placement",
         "/blog/creator-rates-pricing-product-placement/": "Creator rates and pricing",
         "/blog/attribution-for-product-placement/": "Attribution for product placement",
         "/niches/": "Creator niches", "/compare/": "Comparisons"}
    for p in TOOLPAGES + NICHES + COMPARES:
        d[p["path"]] = p["name"]
    return d


def hub_cards(items):
    out = ['        <div class="tg-hub-tools">']
    for href, t, d in items:
        out.append(f'          <a class="tg-tool-card" href="{href}"><strong>{e(t)}</strong><span>{e(d)}</span><em>Open →</em></a>')
    out.append("        </div>")
    return "\n".join(out) + "\n"


def render(p):
    canonical = SITE + p["path"]
    items = [("/", "Home")]
    if p.get("parent") and p["parent"][0] != p["path"]:
        items.append(p["parent"])
    items.append((p["path"], p["name"]))
    crumb_html = " / ".join(f'<a href="{h}">{e(n)}</a>' if i < len(items) - 1 else e(n) for i, (h, n) in enumerate(items))
    crumb_ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (h, n) in enumerate(items)]}
    org = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Billboard Slots", "url": f"{SITE}/",
           "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512}}
    faq = {"@type": "FAQPage", "@id": canonical + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    graph = [org, {"@type": "WebSite", "@id": f"{SITE}/#website", "name": "Billboard Slots", "url": f"{SITE}/", "inLanguage": "en",
                   "publisher": {"@id": f"{SITE}/#organization"}}]
    base = {"@id": canonical + "#webpage", "url": canonical, "name": p["title"], "description": p["desc"], "inLanguage": "en",
            "isPartOf": {"@id": f"{SITE}/#website"}, "publisher": {"@id": f"{SITE}/#organization"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/og-image.png", "width": 1200, "height": 630},
            "dateModified": DATE}
    ogtype = "website"
    if p["kind"] == "tool":
        graph.append({"@type": "SoftwareApplication", "@id": canonical + "#app", "name": p["app"], "url": canonical,
                      "description": p["desc"], "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
                      "browserRequirements": "Requires JavaScript", "isAccessibleForFree": True,
                      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
                      "publisher": {"@id": f"{SITE}/#organization"}})
        graph.append(dict(base, **{"@type": "WebPage", "mainEntity": {"@id": canonical + "#app"}}))
    elif p["kind"] == "hub":
        graph.append(dict(base, **{"@type": "CollectionPage", "hasPart": [
            {"@type": "WebPage", "name": t, "url": SITE + h} for h, t, _ in TOOLS]}))
    elif p["kind"] in ("nichehub", "comparehub"):
        graph.append(dict(base, **{"@type": "CollectionPage"}))
    else:
        ogtype = "article"
        graph.append({"@type": "Article", "@id": canonical + "#article", "headline": p["h1"], "description": p["desc"],
                      "url": canonical, "mainEntityOfPage": {"@id": canonical + "#webpage"}, "inLanguage": "en",
                      "image": f"{SITE}/og-image.png", "datePublished": DATE, "dateModified": DATE,
                      "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
                      "audience": {"@type": "Audience", "audienceType": "Creators and influencers"}})
        graph.append(dict(base, **{"@type": "WebPage"}))
    graph += [crumb_ld, faq]
    ld = {"@context": "https://schema.org", "@graph": graph}
    t, d = e(p["title"]), e(p["desc"])
    parts = [f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" href="/favicon.ico?v=2" sizes="16x16 32x32 48x48" />
    <link rel="icon" type="image/png" sizes="48x48" href="/icon-48.png?v=2" />
    <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v=2" />
    <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v=2" />
    <link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png" />
    <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png" />
    <link rel="manifest" href="/site.webmanifest" />
    <link rel="preload" href="/fonts/inter-latin.ttf" as="font" type="font/ttf" crossorigin />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{t}</title>
    <meta name="description" content="{d}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{canonical}" />
    <meta property="og:type" content="{ogtype}" />
    <meta property="og:site_name" content="Billboard Slots" />
    <meta property="og:locale" content="en_GB" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{t}" />
    <meta property="og:description" content="{d}" />
    <meta property="og:image" content="{SITE}/og-image.png" />
    <meta property="og:image:secure_url" content="{SITE}/og-image.png" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="Billboard Slots: brand products placed in creator videos" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{t}" />
    <meta name="twitter:description" content="{d}" />
    <meta name="twitter:image" content="{SITE}/og-image.png" />
    <meta name="twitter:image:alt" content="Billboard Slots: brand products placed in creator videos" />
    <meta name="theme-color" content="#8e2fe3" />
    <link rel="stylesheet" href="/blog/blog.css" />
    <link rel="stylesheet" href="/landing.css" />
    <link rel="stylesheet" href="/tools.css" />
    <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
    </script>
  </head>
  <body>
""", HEADER]
    parts.append(f"""    <main class="wrap lp-wrap tg-wrap">
      <article>
        <header class="post-head lp-head">
          <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
          <div class="chip">{e(p.get("chip") or ("Creator niche" if p["kind"]=="niche" else "Comparison"))}</div>
          <h1>{e(p["h1"])}</h1>
          <p class="deck">{e(p["deck"])}</p>
        </header>
        <p class="lp-def"><strong>In short:</strong> {e(p["definition"])}</p>
""")
    if p["kind"] == "hub":
        parts.append('        <section aria-labelledby="tools-h">\n          <h2 id="tools-h">Creator tools</h2>\n')
        parts.append(hub_cards(TOOLS))
        parts.append("        </section>\n")
        parts.append('        <div class="article-body lp-body">\n          <h2>Guides by creator niche</h2>\n')
        parts.append("          <ul>\n" + "".join(f'            <li>{A(n["path"], n["h1"])}</li>\n' for n in NICHES) + "          </ul>\n")
        parts.append("          <h2>Comparisons</h2>\n")
        parts.append("          <ul>\n" + "".join(f'            <li>{A(c["path"], c["h1"])}</li>\n' for c in COMPARES) + "          </ul>\n        </div>\n")
    if p["kind"] in ("nichehub", "comparehub"):
        lst = NICHES if p["kind"] == "nichehub" else COMPARES
        parts.append(hub_cards([(x["path"], x["h1"], x["desc"]) for x in lst]))
        parts.append('        <div class="article-body lp-body">\n          <h2>Free creator tools</h2>\n          <ul>\n'
                     + "".join(f'            <li>{A(h, t)}</li>\n' for h, t, _ in TOOLS) + "          </ul>\n        </div>\n")
    if p.get("body"):
        parts.append(p["body"])
    if p["sections"]:
        parts.append('        <div class="article-body lp-body">\n')
        for h, body in p["sections"]:
            parts.append(f"          <h2>{e(h)}</h2>\n          {body}\n")
        parts.append("        </div>\n")
    parts.append(faq_html(p["faq"]))
    parts.append('        <aside class="article-cta lp-cta">\n          <div>\n            <h2>Try Billboard Slots on your own video</h2>\n'
                 '            <p>Upload a video and a product image. Billboard Slots picks a stable scene, places the product and lets you download the finished video.</p>\n'
                 '          </div>\n          <a class="btn" href="/#try">Try Billboard Slots</a>\n        </aside>\n')
    nm = names()
    parts.append('        <section class="lp-links" aria-labelledby="explore-h">\n          <h2 id="explore-h">Explore more</h2>\n          <ul>\n')
    rel = list(p["related"])
    if p["kind"] in ("niche", "compare"):
        for extra in ["/tools/", "/tools/sponsorship-calculator/"]:
            if extra not in rel:
                rel.append(extra)
    for r in rel:
        parts.append(f'            <li><a href="{r}">{e(nm.get(r, r))}</a></li>\n')
    parts.append("          </ul>\n        </section>\n      </article>\n    </main>\n")
    parts.append(footer())
    return "".join(parts)


HUBS = [
    dict(path="/niches/", name="Creator niches", chip="Creator niches", kind="nichehub",
         title="Background Billboard Slots by Creator Niche",
         desc="Guides to background billboard slots and sponsorships for tech YouTubers, gaming streamers, finance, fitness and cooking creators, and podcast studios.",
         h1="Background billboard slots by creator niche",
         deck="Find the background slots, pricing approach and pitch tips that fit your kind of channel.",
         definition="Each niche guide explains where sponsor products fit in that creator's setup, how to package background slots, and how to pitch brands.",
         sections=[], faq=[
             ("Which creator niches are covered?", "Tech YouTubers, gaming streamers, finance creators, fitness creators, cooking creators and video podcast studios."),
             ("What is a background billboard slot?", "A fixed spot in a creator's set, such as a desk, shelf, wall frame or monitor, where a sponsor's product or logo appears."),
             ("Are the guides only for YouTube?", "No. They cover YouTube, TikTok, Instagram, Twitch, Kick and video podcasts."),
             ("Where can I estimate a price?", "Use the free sponsorship and background placement rate calculator."),
             ("How do I show a brand a placement?", "Place the brand's product into a video you already made with Billboard Slots and send the example."),
         ], related=["/tools/", "/verticals/", "/for-creators/"]),
    dict(path="/compare/", name="Comparisons", chip="Comparisons", kind="comparehub",
         title="Creator Sponsorship and Monetization Comparisons",
         desc="Side-by-side comparisons for creators: background ads vs mid-roll sponsors, product placement vs affiliate links, and passive monetization options.",
         h1="Creator sponsorship and monetization comparisons",
         deck="Compare sponsorship formats and income options side by side.",
         definition="These comparison guides set out how common creator sponsorship formats and monetization options differ, and when each fits.",
         sections=[], faq=[
             ("Which comparisons are available?", "Background ads vs mid-roll sponsors, product placement vs affiliate links, and passive creator monetization options."),
             ("What is a background ad?", "A sponsor's product or logo placed in the scene behind the creator, rather than in a dedicated segment."),
             ("Can creators combine these options?", "Yes. Many creators combine placements, segments, affiliate links and platform revenue."),
             ("Where can I compare prices?", "Use the free sponsorship and background placement rate calculator."),
             ("Do sponsored formats need disclosure?", "Yes. Paid partnerships should be disclosed according to local rules and platform settings."),
         ], related=["/tools/", "/for-creators/", "/glossary/"]),
]


# ------------------------------------------------------------------ wiring
def all_pages():
    return TOOLPAGES + HUBS + NICHES + COMPARES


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
    if add:
        sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
        sm_path.write_text(sm, encoding="utf-8")
    return len(re.findall(r"<loc>", sm))


def llms():
    f = PUB / "llms.txt"
    txt = f.read_text(encoding="utf-8")
    if "## Free creator tools" in txt:
        return
    block = ["## Free creator tools", ""]
    for p in TOOLPAGES:
        block.append(f"- [{p['h1']}]({SITE}{p['path']}): {p['desc']}")
    block += ["", "## Creator niches and comparisons", ""]
    for p in HUBS + NICHES + COMPARES:
        block.append(f"- [{p['h1']}]({SITE}{p['path']}): {p['desc']}")
    block.append("")
    txt = txt.replace("\n## Blog\n", "\n" + "\n".join(block) + "\n## Blog\n", 1)
    f.write_text(txt, encoding="utf-8")


FAV_OLD = '<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48" />'
FAV_NEW = ('<link rel="icon" href="/favicon.ico?v=2" sizes="16x16 32x32 48x48" />\n'
           '    <link rel="icon" type="image/png" sizes="48x48" href="/icon-48.png?v=2" />')


def favicons():
    files = list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]
    gens = [ROOT / "scripts" / "seo" / "build_pages.py", ROOT / "scripts" / "blog" / "build_blog.py"]
    n = 0
    for f in files:
        s = f.read_text(encoding="utf-8")
        o = s
        s = s.replace('<link rel="icon" href="%BASE_URL%favicon.ico" sizes="16x16 32x32 48x48" />',
                      '<link rel="icon" href="%BASE_URL%favicon.ico?v=2" sizes="16x16 32x32 48x48" />\n    <link rel="icon" type="image/png" sizes="48x48" href="%BASE_URL%icon-48.png?v=2" />')
        s = s.replace(FAV_OLD, FAV_NEW)
        s = s.replace('href="/favicon-16.png"', 'href="/favicon-16.png?v=2"').replace('href="/favicon-32.png"', 'href="/favicon-32.png?v=2"')
        s = s.replace('href="%BASE_URL%favicon-16.png"', 'href="%BASE_URL%favicon-16.png?v=2"').replace('href="%BASE_URL%favicon-32.png"', 'href="%BASE_URL%favicon-32.png?v=2"')
        if s != o:
            f.write_text(s, encoding="utf-8"); n += 1
    for f in gens:
        s = f.read_text(encoding="utf-8")
        o = s
        s = s.replace('<link rel="icon" href="{BASE}favicon.ico" sizes="16x16 32x32 48x48" />',
                      '<link rel="icon" href="{BASE}favicon.ico?v=2" sizes="16x16 32x32 48x48" />\n    <link rel="icon" type="image/png" sizes="48x48" href="{BASE}icon-48.png?v=2" />')
        s = s.replace(FAV_OLD, FAV_NEW)
        s = s.replace('href="{BASE}favicon-16.png"', 'href="{BASE}favicon-16.png?v=2"').replace('href="{BASE}favicon-32.png"', 'href="{BASE}favicon-32.png?v=2"')
        s = s.replace('href="/favicon-16.png"', 'href="/favicon-16.png?v=2"').replace('href="/favicon-32.png"', 'href="/favicon-32.png?v=2"')
        if s != o:
            f.write_text(s, encoding="utf-8"); n += 1
    return n


OLD_FOOT = '<a href="/tools/creator-rate-calculator/">Rate calculator</a>'
NEW_FOOT = '<a href="/tools/">Free tools</a>\n          <a href="/tools/sponsorship-calculator/">Sponsorship calculator</a>\n          ' + OLD_FOOT


def footers():
    n = 0
    for f in list(PUB.rglob("*.html")) + [ROOT / "client" / "index.html"]:
        s = f.read_text(encoding="utf-8")
        if OLD_FOOT in s and '<a href="/tools/">Free tools</a>' not in s:
            s = s.replace(OLD_FOOT, NEW_FOOT)
            if f == ROOT / "client" / "index.html":
                s = s.replace(OLD_FOOT.replace('"/tools', '"/tools'), NEW_FOOT)  # no-op safety
            f.write_text(s, encoding="utf-8"); n += 1
    # homepage uses absolute paths in prerender; React source
    app = ROOT / "client" / "src" / "App.jsx"
    s = app.read_text(encoding="utf-8")
    o = s
    old = '<a href={BASE + "tools/creator-rate-calculator/"}>Rate calculator</a>'
    if '<a href={BASE + "tools/"}>Free tools</a>' not in s:
        s = s.replace(old, '<a href={BASE + "tools/"}>Free tools</a>\n          <a href={BASE + "tools/sponsorship-calculator/"}>Sponsorship calculator</a>\n          ' + old, 1)
    anchor = '            <li><a href={BASE + "tools/creator-rate-calculator/"}>Creator rate calculator for brand deals</a></li>\n'
    if 'Free creator tools' not in s:
        add = ('            <li><a href={BASE + "tools/"}>Free creator tools</a></li>\n'
               '            <li><a href={BASE + "tools/sponsorship-calculator/"}>Sponsorship and background placement rate calculator</a></li>\n'
               '            <li><a href={BASE + "tools/media-kit-generator/"}>Creator media kit and background slot card generator</a></li>\n'
               '            <li><a href={BASE + "tools/pitch-email-generator/"}>Brand sponsorship pitch email generator</a></li>\n'
               '            <li><a href={BASE + "niches/"}>Background billboard slots by creator niche</a></li>\n'
               '            <li><a href={BASE + "compare/"}>Creator sponsorship and monetization comparisons</a></li>\n')
        s = s.replace(anchor, anchor + add, 1)
    if s != o:
        app.write_text(s, encoding="utf-8"); n += 1
    idx = ROOT / "client" / "index.html"
    s = idx.read_text(encoding="utf-8")
    o = s
    a2 = '<li><a href="/tools/creator-rate-calculator/">Creator rate calculator for brand deals</a></li>'
    if 'href="/tools/media-kit-generator/"' not in s:
        s = s.replace(a2, a2 + '<li><a href="/tools/">Free creator tools</a></li><li><a href="/tools/sponsorship-calculator/">Sponsorship and background placement rate calculator</a></li><li><a href="/tools/media-kit-generator/">Creator media kit and background slot card generator</a></li><li><a href="/tools/pitch-email-generator/">Brand sponsorship pitch email generator</a></li><li><a href="/niches/">Background billboard slots by creator niche</a></li><li><a href="/compare/">Creator sponsorship and monetization comparisons</a></li>', 1)
    if s != o:
        idx.write_text(s, encoding="utf-8"); n += 1
    # generators for footers
    for g, base in [(ROOT / "scripts" / "seo" / "build_pages.py", "/"), (ROOT / "scripts" / "blog" / "build_blog.py", "{BASE}")]:
        s = g.read_text(encoding="utf-8")
        o = s
        if g.name == "build_pages.py":
            s = s.replace('("/glossary/", "Glossary"), ("/tools/creator-rate-calculator/", "Rate calculator"),',
                          '("/glossary/", "Glossary"), ("/tools/", "Free tools"), ("/tools/sponsorship-calculator/", "Sponsorship calculator"), ("/tools/creator-rate-calculator/", "Rate calculator"),')
        else:
            oldb = '<a href="{BASE}tools/creator-rate-calculator/">Rate calculator</a>'
            if '<a href="{BASE}tools/">Free tools</a>' not in s:
                s = s.replace(oldb, '<a href="{BASE}tools/">Free tools</a>\n          <a href="{BASE}tools/sponsorship-calculator/">Sponsorship calculator</a>\n          ' + oldb)
        s = s.replace('<link rel="stylesheet" href="/landing.css" />', '<link rel="stylesheet" href="/landing.css" />')
        if s != o:
            g.write_text(s, encoding="utf-8"); n += 1
    return n


def main():
    pages = all_pages()
    existing_sm = set(re.findall(r"<loc>(.*?)</loc>", (PUB / "sitemap.xml").read_text(encoding="utf-8")))
    for p in pages:
        assert len(p["title"]) <= 60, (p["path"], len(p["title"]), p["title"])
        print("desc", len(p["desc"]), p["path"]) if len(p["desc"]) > 160 else None
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
        print(f"{len(p['title']):3d} {len(p['desc']):3d}  {p['path']}")
    print("wired files:", favicons(), footers())
    llms()
    print("sitemap urls:", sitemap([p["path"] for p in pages]))


if __name__ == "__main__":
    main()
