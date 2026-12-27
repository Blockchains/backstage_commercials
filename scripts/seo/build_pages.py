#!/usr/bin/env python3
"""Build the Billboard Slots landing pages (audiences, platforms, verticals, glossary hub, rate calculator).

Writes static HTML into client/public/<path>/index.html, plus client/public/llms.txt, and
regenerates client/public/sitemap.xml (run scripts/blog/build_blog.py first, which writes the
blog part of the sitemap). Reuses the blog stylesheet and header/footer look.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUB = ROOT / "client" / "public"
SITE = "https://billboardslots.com"
DATE = "2026-12-16"
e = html.escape

B = "/blog/"
POSTS = {
    "future": ("product-placement-in-creator-content-future-of-advertising", "Why Product Placement in Creator Content Is the Future of Advertising"),
    "fatigue": ("ad-fatigue-and-the-limits-of-interruptive-ads", "Ad Fatigue and the Limits of Interruptive Advertising"),
    "economy": ("creator-economy-growth-brand-budgets", "The Creator Economy Keeps Growing, and Brand Budgets Are Following"),
    "trust": ("trust-and-authenticity-in-creator-recommendations", "Trust and Authenticity in Creator Recommendations"),
    "shop": ("shoppable-video-and-social-commerce", "Shoppable Video and Social Commerce: From Watching to Buying"),
    "ai": ("ai-virtual-product-placement-explained", "AI Virtual Product Placement Explained: Inserting Products After Production"),
    "measure": ("measuring-product-placement-in-creator-content", "Measuring Product Placement in Creator Content"),
    "disclose": ("disclosure-rules-for-product-placement", "Disclosure Rules for Product Placement: FTC, ASA, CAP and Ofcom Guidance"),
    "howto": ("how-to-product-placement-for-brands-and-creators", "How to Use Product Placement in Creator Content: A Guide for Brands and Creators"),
    "rates": ("creator-rates-pricing-product-placement", "Creator Rates and Pricing for Product Placement: What Shapes the Deal"),
    "choose": ("how-to-choose-creators-for-product-placement", "How to Choose Creators for Product Placement"),
    "scene": ("scene-selection-for-product-placement", "Scene Selection for Product Placement: How to Find the Right Moment in a Video"),
    "safety": ("brand-safety-creator-product-placement", "Brand Safety in Creator Product Placement"),
    "platforms": ("product-placement-youtube-tiktok-instagram", "Product Placement on YouTube, TikTok and Instagram: What Differs by Platform"),
    "gaming": ("product-placement-gaming-virtual-worlds", "Product Placement in Gaming and Virtual Worlds"),
    "smb": ("product-placement-small-businesses", "Product Placement for Small Businesses: A Practical Starting Guide"),
    "roi": ("roi-framework-product-placement", "An ROI Framework for Product Placement in Creator Content"),
    "contracts": ("contracts-usage-rights-creator-product-placement", "Contracts and Usage Rights for Creator Product Placement"),
    "ethics": ("ethics-of-ai-product-placement", "The Ethics of AI Product Placement"),
    "ftcasa": ("ftc-asa-eu-disclosure-differences", "FTC, ASA and EU Disclosure Rules: How Product Placement Requirements Differ"),
    "retail": ("retail-media-and-product-placement", "Retail Media and Product Placement: Connecting Creator Content with the Point of Sale"),
    "attrib": ("attribution-for-product-placement", "Attribution for Product Placement in Creator Content"),
    "evergreen": ("evergreen-versus-campaign-creator-content", "Evergreen versus Campaign Content: Where Product Placement Lasts Longest"),
    "glossary": ("product-placement-glossary", "Product Placement Glossary: Key Terms for Brands and Creators"),
}


def post(key):
    slug, title = POSTS[key]
    return f'<a href="{B}{slug}/">{e(title)}</a>'


def L(href, text):
    return f'<a href="{href}">{e(text)}</a>'


PAGES = []


def page(**kw):
    PAGES.append(kw)


# ---------------------------------------------------------------- audiences
page(
    path="/for-creators/", name="For creators", chip="For creators and influencers",
    title="Product Placement for Creators: Pitch Brand Deals",
    desc="For YouTubers, TikTokers, Instagram creators and streamers: place brand products in videos you already made and pitch sponsors with a finished example.",
    h1="Product placement for creators and influencers",
    deck="Show a sponsor how their product looks in your own videos, without filming anything again.",
    definition="Product placement for creators means a brand's product appears inside a creator's video, for example on a desk, shelf or counter in the background, as part of a paid or otherwise commercial partnership.",
    sections=[
        ("Why a placed example helps a pitch",
         "<p>A written pitch asks a brand to imagine its product in your content. A video with the product already placed in one of your scenes shows it. Billboard Slots takes a video you have already made and a product image, finds a stable scene, places the product on a background surface and gives you the finished video to send or post.</p>"
         "<p>Because the placement goes into footage you already have, you can prepare examples for several brands from the same videos, and you can look at older videos in your back catalogue as well as new ones.</p>"),
        ("A simple pitch workflow",
         '<ol class="lp-steps">'
         "<li><strong>Choose the videos.</strong> Pick clips with a steady shot and a clear, flat background surface such as a table, shelf or worktop. " + post("scene") + " explains what makes a scene work.</li>"
         "<li><strong>Pick brands that fit your content.</strong> Choose products your audience would expect to see in your videos, and check the brand's own rules on creator partnerships.</li>"
         "<li><strong>Place the product.</strong> Upload the video and the product image, review the before and after, and download the result as MP4 or WebM.</li>"
         "<li><strong>Send the pitch.</strong> Include the placed video, where the product appears, how long it is on screen, and your terms. Use the " + L("/tools/creator-rate-calculator/", "creator rate calculator") + " to lay out your fee.</li>"
         "<li><strong>Agree disclosure and rights in writing.</strong> Settle how the placement will be disclosed and what the brand may do with the video before you publish.</li>"
         "</ol>"),
        ("What to settle before you publish",
         "<ul>"
         "<li><strong>Disclosure.</strong> A paid placement is a commercial relationship. Rules differ by country and platform; start with " + post("disclose") + ".</li>"
         "<li><strong>Usage rights and exclusivity.</strong> Know whether the brand can reuse your video in its own ads, and for how long. See " + post("contracts") + ".</li>"
         "<li><strong>Pricing.</strong> Fees depend on audience, deliverables, rights and duration. See " + post("rates") + ".</li>"
         "<li><strong>Authenticity.</strong> Placements work best when the product suits your content and your audience. See " + post("trust") + ".</li>"
         "</ul>"),
        ("Guides by platform",
         "<p>Each platform handles branded content differently. See the guides for " + L("/platforms/youtube/", "YouTube") + ", " + L("/platforms/tiktok/", "TikTok") + ", " + L("/platforms/instagram/", "Instagram") + " and " + L("/platforms/twitch/", "Twitch and streamers") + ", or browse " + L("/verticals/", "placements by niche") + ".</p>"),
    ],
    faq=[
        ("Do I need to reshoot my videos to add a brand product?", "No. Billboard Slots places the product into a video you have already made. It finds a stable scene, places the product on a background surface and lets you download the finished video."),
        ("What do I need to get started?", "One of your videos (MP4, MOV or WebM), an image of the brand's product, and optionally a link to the product page."),
        ("Can I use older videos from my channel?", "Yes. Previously published videos can be used as the starting footage, which lets you prepare placement examples from your back catalogue."),
        ("Do I have to disclose a placed product?", "If the placement is part of a paid or otherwise commercial relationship, disclosure rules can apply, and they differ between the US, the UK, the EU and each platform. Check the rules that apply to you before publishing."),
    ],
    related=["/for-brands/", "/platforms/", "/tools/creator-rate-calculator/", "/glossary/"],
    posts=["howto", "rates", "scene", "disclose"],
)

page(
    path="/for-brands/", name="For brands", chip="For brands and sponsors",
    title="Product Placement in Creator Videos: Guide for Brands",
    desc="How brands can place products inside creator and influencer videos: choosing creators, reviewing placements, disclosure, usage rights and measuring results.",
    h1="Product placement in creator videos, for brands",
    deck="See your product inside the videos creators already publish, and plan placements that fit the content.",
    definition="For a brand, product placement in creator content means paying for, or otherwise supporting, the appearance of its product inside a creator's or influencer's video, rather than running a separate ad before or during it.",
    sections=[
        ("See the product in context before you commit",
         "<p>Creators can use Billboard Slots to place a product image into videos they have already made and send the result as part of a pitch. That gives a brand a concrete preview of how its product sits in the creator's scenes, lighting and framing, instead of a description.</p>"),
        ("Planning a creator placement",
         '<ol class="lp-steps">'
         "<li><strong>Define the goal.</strong> Awareness, consideration or sales each call for different measures. " + post("roi") + " sets out a framework.</li>"
         "<li><strong>Choose creators whose content fits the product.</strong> Look at audience fit, content style and brand safety. See " + post("choose") + " and " + post("safety") + ".</li>"
         "<li><strong>Review the placement.</strong> Check that the product is visible, looks natural on its surface and does not misrepresent what it is.</li>"
         "<li><strong>Agree terms.</strong> Fee, deliverables, usage rights, exclusivity and disclosure responsibilities belong in the agreement. See " + post("contracts") + ".</li>"
         "<li><strong>Measure.</strong> Track views, engagement, clicks and brand measures, and decide attribution before launch. See " + post("measure") + " and " + post("attrib") + ".</li>"
         "</ol>"),
        ("Where placements can appear",
         "<p>Placements can run on " + L("/platforms/", "different platforms") + " and in " + L("/verticals/", "different creator niches") + ", from beauty routines to gaming setups. Evergreen videos can keep being watched long after publication, which is covered in " + post("evergreen") + ".</p>"),
        ("Disclosure and trust",
         "<p>Audiences and regulators expect commercial relationships to be clear. Compare requirements in " + post("ftcasa") + ", and read about audience trust in " + post("trust") + " and the " + post("ethics") + ".</p>"),
    ],
    faq=[
        ("How can a brand see its product in a creator's video before agreeing a deal?", "A creator can place the brand's product image into one of their existing videos with Billboard Slots and share the finished video as part of the pitch."),
        ("What should a placement agreement cover?", "Typically the fee, the deliverables, where and how long the product appears, usage rights, exclusivity, disclosure responsibilities and how results will be reported."),
        ("How do brands measure product placement in creator content?", "Common measures include views, watch time around the placement, engagement, clicks to the product page, brand lift studies and sales attribution. The right mix depends on the campaign goal."),
        ("Is product placement in creator videos treated as advertising?", "When there is a commercial relationship, disclosure rules for advertising and endorsements can apply. The details differ by country and platform."),
    ],
    related=["/for-creators/", "/verticals/", "/platforms/", "/whitepaper/"],
    posts=["choose", "roi", "safety", "contracts"],
)

# ---------------------------------------------------------------- platforms
page(
    path="/platforms/", name="Platforms", chip="Platform guides",
    title="Creator Ad Slots by Platform: YouTube, TikTok and More",
    desc="Guides to product placement and brand slots in creator videos on YouTube, TikTok, Instagram and Twitch, with disclosure pointers and links to deeper articles.",
    h1="Creator ad slots and product placement by platform",
    deck="How placements in creator videos work on each major platform, and what to check before you publish.",
    definition="A creator ad slot is a place inside a creator's video where a brand can appear, such as a background surface in a scene or a sponsored segment. Billboard Slots focuses on product placements inside the scene.",
    sections=[
        ("Choose a platform",
         '<div class="lp-cards">'
         + "".join(f'<a class="lp-card" href="{h}"><strong>{e(t)}</strong><span>{e(d)}</span></a>' for h, t, d in [
             ("/platforms/youtube/", "YouTube", "Long-form videos, Shorts, and a back catalogue that keeps getting views."),
             ("/platforms/tiktok/", "TikTok", "Vertical short videos where the background is part of the look."),
             ("/platforms/instagram/", "Instagram", "Reels and video posts from creators and influencers."),
             ("/platforms/twitch/", "Twitch and streamers", "Streams and recorded VODs with desks, shelves and setups."),
         ]) + "</div>"),
        ("What changes between platforms",
         "<p>Formats, aspect ratios, branded content tools and disclosure options differ by platform. " + post("platforms") + " compares YouTube, TikTok and Instagram in detail, and " + post("shop") + " covers shopping features around video.</p>"),
    ],
    faq=[
        ("Which platforms does Billboard Slots work with?", "Billboard Slots works on video files. You upload a video you have made, place the product, download the result and publish it wherever you post, such as YouTube, TikTok, Instagram or Twitch."),
        ("Does the video format matter?", "Both horizontal and vertical videos can be used. A steady shot with a clear background surface gives the placement a natural spot."),
    ],
    related=["/for-creators/", "/verticals/", "/glossary/"],
    posts=["platforms", "shop", "evergreen"],
    hub=True,
)

page(
    path="/platforms/youtube/", name="YouTube", chip="Platform guide", parent=("/platforms/", "Platforms"),
    title="YouTube Product Placement for Creators: Brand Slots",
    desc="Product placement for YouTube creators: where products fit in long-form videos and Shorts, how to pitch sponsors with placed examples, and disclosure pointers.",
    h1="YouTube product placement for creators",
    deck="Turn videos you have already uploaded, and new ones, into pitch material for sponsors.",
    definition="YouTube product placement is the appearance of a brand's product inside a YouTube video, such as on a desk or shelf behind the creator, as part of a sponsorship or brand deal.",
    sections=[
        ("Where products fit in YouTube videos",
         "<ul>"
         "<li><strong>Long-form videos.</strong> Setups such as desks, kitchen counters, studio shelves and workbenches often stay in shot, which gives a background placement room to be seen.</li>"
         "<li><strong>Shorts.</strong> Vertical clips are short, so a placement works best in a steady shot where the surface is clearly visible.</li>"
         "<li><strong>Back catalogue.</strong> Older videos can keep receiving views, so they can be considered when preparing placement examples. See " + post("evergreen") + ".</li>"
         "</ul>"),
        ("Pitching sponsors on YouTube",
         "<p>Prepare a placed version of one of your videos, note the timestamp where the product appears, and send it with your rates and terms. The " + L("/tools/creator-rate-calculator/", "rate calculator") + " helps you set out a fee, usage rights and extras in one summary.</p>"),
        ("Disclosure",
         "<p>YouTube provides tools for creators to mark content that includes paid promotion, and national advertising rules still apply. Read " + post("disclose") + " and " + post("platforms") + ".</p>"),
    ],
    faq=[
        ("Can I add a product placement to a YouTube video I already published?", "You can use the video file of an existing video to create a version with the product placed. Whether and how you replace or republish it is up to you and the brand."),
        ("Do YouTube placements need to be disclosed?", "If the placement is paid or otherwise incentivised, disclose it according to YouTube's paid promotion tools and the advertising rules in your country."),
        ("What makes a good scene for a placement?", "A stable shot with little camera movement and a flat, visible background surface where the product can sit naturally."),
    ],
    related=["/platforms/tiktok/", "/platforms/instagram/", "/for-creators/", "/tools/creator-rate-calculator/"],
    posts=["platforms", "scene", "disclose"],
)

page(
    path="/platforms/tiktok/", name="TikTok", chip="Platform guide", parent=("/platforms/", "Platforms"),
    title="TikTok Product Placement for Creators and Influencers",
    desc="Product placement for TikTok creators: placing brand products in vertical videos, picking steady scenes, pitching brand deals and disclosing commercial content.",
    h1="TikTok product placement for creators",
    deck="Show brands how their product looks in your vertical videos, using clips you have already made.",
    definition="TikTok product placement is the appearance of a brand's product inside a TikTok video, for example in the background of a routine or review, as part of a commercial partnership.",
    sections=[
        ("Placements in vertical short videos",
         "<p>TikTok videos are vertical and often fast. A background placement reads best when the camera is steady and the product sits on a visible surface, such as a dressing table, kitchen counter or desk. Keep the product clear of on-screen captions and interface elements near the edges of the frame.</p>"),
        ("Pitching brand deals",
         "<p>Send a placed version of a recent video together with a short note on where the product appears. If you work with several brands, prepare one example per brand from the same clips. See " + post("howto") + ".</p>"),
        ("Disclosure",
         "<p>TikTok offers a content disclosure setting for branded content, and national rules apply as well. See " + post("disclose") + " and " + post("ftcasa") + ".</p>"),
    ],
    faq=[
        ("Can Billboard Slots place products in vertical videos?", "Yes. Upload your vertical video and the product image; Billboard Slots finds a stable scene and places the product on a background surface."),
        ("Should TikTok product placements be disclosed?", "If there is a commercial relationship with the brand, use TikTok's disclosure setting for branded content and follow the advertising rules that apply where you are."),
        ("Which TikTok scenes suit a background placement?", "Steady shots where a flat surface such as a table, shelf or counter is clearly visible and not covered by captions."),
    ],
    related=["/platforms/youtube/", "/platforms/instagram/", "/verticals/beauty/", "/for-creators/"],
    posts=["platforms", "trust", "disclose"],
)

page(
    path="/platforms/instagram/", name="Instagram", chip="Platform guide", parent=("/platforms/", "Platforms"),
    title="Instagram Product Placement for Creators: Reels Guide",
    desc="Product placement for Instagram creators and influencers: brand products in Reels and video posts, pitching sponsors, and labelling branded content.",
    h1="Instagram product placement for creators",
    deck="Put brand products into the Reels and videos you already make, and pitch sponsors with a finished example.",
    definition="Instagram product placement is the appearance of a brand's product inside a creator's Reel or video post as part of a paid partnership or other commercial relationship.",
    sections=[
        ("Placements in Reels and video posts",
         "<p>Reels are vertical, while some video posts use other aspect ratios. In both, a placement works best on a steady shot with a clear background surface. Lifestyle, beauty, food and fitness creators often film in settings with shelves, counters and tables that suit background placements.</p>"),
        ("Pitching sponsors",
         "<p>Share the placed video with the brand, explain the scene and timing, and include your rates. Agree usage rights early if the brand wants to reuse the video. See " + post("contracts") + ".</p>"),
        ("Disclosure",
         "<p>Instagram provides a paid partnership label for branded content, and national advertising rules apply. See " + post("disclose") + ".</p>"),
    ],
    faq=[
        ("Can I place a product in an Instagram Reel I already made?", "Yes. Upload the Reel's video file and the product image, review the before and after, and download the placed version."),
        ("Should Instagram placements be labelled?", "If the placement is part of a paid partnership or other commercial relationship, label it with Instagram's paid partnership tools and follow local advertising rules."),
        ("Can brands reuse my placed video?", "Only if your agreement gives them usage rights. Set out where, how and for how long the brand may reuse it."),
    ],
    related=["/platforms/tiktok/", "/platforms/youtube/", "/verticals/fitness/", "/for-creators/"],
    posts=["platforms", "contracts", "disclose"],
)

page(
    path="/platforms/twitch/", name="Twitch and streamers", chip="Platform guide", parent=("/platforms/", "Platforms"),
    title="Twitch and Streamer Product Placement: Sponsor Slots",
    desc="Product placement for streamers: brand products in recorded streams and clips, pitching sponsors with placed examples, and disclosure pointers for Twitch.",
    h1="Product placement for Twitch streamers",
    deck="Use recorded streams and clips to show sponsors how their product looks in your setup.",
    definition="Streamer product placement is the appearance of a brand's product inside a stream, recorded VOD or clip, for example on a desk or shelf in the streamer's setup, as part of a sponsorship.",
    sections=[
        ("Recorded streams and clips",
         "<p>Billboard Slots works on video files, so streamers can use recorded streams, highlights or clips rather than a live broadcast. Setups often include desks, shelves and backgrounds that stay in shot, which can suit a background placement. Gaming content has its own placement conventions, covered in " + post("gaming") + ".</p>"),
        ("Pitching sponsors",
         "<p>Pick a recorded segment with a steady camera, place the product, and send the clip with your terms. The " + L("/verticals/gaming/", "gaming placements guide") + " covers product types that fit gaming content.</p>"),
        ("Disclosure",
         "<p>Sponsored streams and clips are commercial content, and advertising disclosure rules apply. See " + post("disclose") + ".</p>"),
    ],
    faq=[
        ("Does Billboard Slots place products in live streams?", "No. It works on video files, so streamers use recordings, VODs or clips."),
        ("Which stream recordings suit a placement?", "Segments with a fixed camera and a visible desk, shelf or background surface."),
        ("Do sponsored stream clips need disclosure?", "If there is a commercial relationship with the brand, disclosure rules for advertising apply, so make the relationship clear to viewers."),
    ],
    related=["/verticals/gaming/", "/platforms/", "/for-creators/"],
    posts=["gaming", "disclose", "rates"],
)

# ---------------------------------------------------------------- verticals
page(
    path="/verticals/", name="Niches", chip="Creator niches",
    title="Product Placement Ideas by Creator Niche | Billboard Slots",
    desc="Product placement ideas for beauty, gaming, tech, fitness and food creators: which products fit, which scenes work, and how to pitch brands in each niche.",
    h1="Product placement ideas by creator niche",
    deck="Which products and scenes suit each type of creator content.",
    definition="A creator niche is the main topic of a creator's content, such as beauty, gaming or food. The niche shapes which products look natural in a scene and which brands are a good fit.",
    sections=[
        ("Browse niches",
         '<div class="lp-cards">'
         + "".join(f'<a class="lp-card" href="{h}"><strong>{e(t)}</strong><span>{e(d)}</span></a>' for h, t, d in [
             ("/verticals/beauty/", "Beauty", "Skincare, cosmetics and fragrance on dressing tables and shelves."),
             ("/verticals/gaming/", "Gaming", "Headsets, controllers, drinks and accessories in gaming setups."),
             ("/verticals/tech/", "Tech", "Devices, audio and accessories on desks and workbenches."),
             ("/verticals/fitness/", "Fitness", "Bottles, supplements and equipment in home gyms and studios."),
             ("/verticals/food/", "Food and drink", "Packaged food, drinks and appliances in kitchens."),
         ]) + "</div>"),
        ("Choosing products that fit",
         "<p>A placement looks natural when the product belongs in the setting and matches the audience's interests. " + post("trust") + " looks at authenticity, and " + post("smb") + " covers smaller brands starting with placements.</p>"),
    ],
    faq=[
        ("Which products suit background placement?", "Products that can stand on a flat surface and are recognisable at a glance, such as bottles, boxes, cans, devices and packaged goods."),
        ("Can any creator niche use product placement?", "Any niche with scenes that show a stable background surface can, but the product should fit the setting and the audience."),
    ],
    related=["/for-creators/", "/for-brands/", "/platforms/"],
    posts=["trust", "smb", "howto"],
    hub=True,
)

VERTS = [
    ("beauty", "Beauty", "Beauty Product Placement for Creators and Influencers",
     "Product placement ideas for beauty creators: skincare, cosmetics and fragrance in routines and tutorials, scene tips, and how to pitch beauty brands.",
     "Beauty product placement is the appearance of skincare, cosmetics, haircare or fragrance products inside a beauty creator's video, such as on a dressing table or bathroom shelf, as part of a brand partnership.",
     [("Products that fit beauty content", "<p>Skincare bottles and jars, cosmetics palettes, haircare and fragrance packaging are easy to recognise and can stand on a flat surface. They suit tutorials, routines, get-ready-with-me videos and reviews.</p>"),
      ("Scenes that work", "<p>Dressing tables, bathroom shelves, vanities and well-lit counters often stay in shot behind the creator. Choose a steady shot where the surface is visible and not covered by captions or stickers.</p>")],
     [("Which beauty products work best as background placements?", "Products with recognisable packaging that can stand on a surface, such as bottles, jars, palettes and boxes."),
      ("Where should a beauty product be placed in the scene?", "On a visible, flat background surface such as a dressing table or shelf, away from the creator's hands and face so it stays visible."),
      ("How can beauty creators pitch brands?", "Place the brand's product into one of your routine or tutorial videos, review the result, and send it with your rates and terms.")]),
    ("gaming", "Gaming", "Gaming Product Placement for Creators and Streamers",
     "Product placement ideas for gaming creators and streamers: accessories, drinks and gear in gaming setups, scene tips, and how to pitch brands.",
     "Gaming product placement is the appearance of a brand's product inside a gaming creator's video or recorded stream, for example on a desk or shelf in the setup, as part of a sponsorship.",
     [("Products that fit gaming content", "<p>Headsets, controllers, keyboards, drinks, snacks and collectibles fit naturally into gaming setups. In-game advertising inside the game itself is a separate format, explained in " + post("gaming") + ".</p>"),
      ("Scenes that work", "<p>Desk setups, shelves with collectibles and backgrounds behind the player often stay fixed. Recorded streams, highlights and setup tours can provide steady shots.</p>")],
     [("Can products be placed in recorded streams?", "Yes. Billboard Slots works on video files, so recorded streams, highlights and clips can be used."),
      ("Is background placement the same as in-game advertising?", "No. Background placement puts a product into the filmed scene around the creator, while in-game advertising appears inside the game itself."),
      ("Which gaming scenes suit a placement?", "Fixed-camera shots of a desk or shelf where the surface is clearly visible.")]),
    ("tech", "Tech", "Tech Product Placement for Creators: Sponsor Guide",
     "Product placement ideas for tech creators: devices, audio and accessories on desks and workbenches, scene tips, and how to pitch tech brands.",
     "Tech product placement is the appearance of a device, accessory or gadget inside a tech creator's video, for example on a desk or workbench, as part of a brand deal.",
     [("Products that fit tech content", "<p>Headphones, speakers, smart watches, keyboards, chargers and packaged accessories are recognisable and sit well on desks. They suit reviews, desk setup tours, tutorials and productivity videos.</p>"),
      ("Scenes that work", "<p>Desks, workbenches and shelves behind the creator often remain steady through a video. Pick a shot where the surface is in focus and the product will not be covered by the creator's hands.</p>")],
     [("Which tech products suit background placement?", "Recognisable devices and accessories that can rest on a desk or shelf, such as headphones, speakers, watches and packaged accessories."),
      ("Can I show a sponsor how its device looks in my setup?", "Yes. Place the product image into one of your setup or review videos and share the result with the brand."),
      ("What should I check before publishing a tech placement?", "That the product looks accurate, the placement is disclosed if it is commercial, and usage rights are agreed.")]),
    ("fitness", "Fitness", "Fitness Product Placement for Creators and Influencers",
     "Product placement ideas for fitness creators: bottles, supplements, apparel and equipment in home gyms and studios, with scene tips and sponsor pitch advice.",
     "Fitness product placement is the appearance of a fitness or wellness product, such as a drinks bottle, supplement tub or piece of equipment, inside a fitness creator's video as part of a partnership.",
     [("Products that fit fitness content", "<p>Water bottles, shakers, supplement tubs, folded apparel and compact equipment fit gyms, studios and home workout spaces. They suit workout routines, challenges and nutrition videos.</p>"),
      ("Scenes that work", "<p>Benches, racks, shelves and floors against a wall can hold a product. Workouts involve movement, so choose a steady shot, or a moment between exercises, where the background stays still.</p>")],
     [("Which fitness products work as background placements?", "Products that stand on a surface and are recognisable, such as bottles, shakers, supplement tubs and compact equipment."),
      ("Can placements work in workout videos with lots of movement?", "Yes, if you choose a stable shot or a moment where the camera and background are still."),
      ("How do fitness creators pitch brands?", "Send a placed version of a workout or nutrition video, with the scene, timing, your rates and disclosure plans.")]),
    ("food", "Food and drink", "Food and Drink Product Placement for Creators",
     "Product placement ideas for food and drink creators: packaged food, beverages and appliances in kitchens, scene tips and advice on pitching food brands.",
     "Food and drink product placement is the appearance of a packaged food, beverage or kitchen product inside a food creator's video, for example on a counter or shelf, as part of a brand partnership.",
     [("Products that fit food content", "<p>Packaged foods, drinks, sauces, coffee and small appliances are recognisable on kitchen counters and shelves. They suit recipes, taste tests, meal prep and kitchen tours.</p>"),
      ("Scenes that work", "<p>Counters, islands and open shelves often stay in shot. Choose a moment where the surface is clear and the product does not get covered by ingredients or hands.</p>")],
     [("Which food products suit background placement?", "Recognisable packaged goods and drinks that can stand on a counter or shelf, and small appliances."),
      ("Where should a food product go in the scene?", "On a clear part of the counter, island or shelf in the background, where it stays visible during the scene."),
      ("Do food placements need disclosure?", "If the placement is part of a paid or otherwise commercial relationship, disclosure rules can apply.")]),
]
for slug, name, title, desc, definition, secs, faq in VERTS:
    others = [f"/verticals/{s}/" for s, *_ in VERTS if s != slug][:3]
    page(
        path=f"/verticals/{slug}/", name=name, chip="Creator niche", parent=("/verticals/", "Niches"),
        title=title, desc=desc, h1={"tech": "Tech Product Placement for Creators and Influencers"}.get(slug, title.split(":")[0]), deck="Products, scenes and pitch tips for this niche.",
        definition=definition,
        sections=secs + [("Pitching brands in this niche", "<p>Place the brand's product into one of your videos, review the before and after, and send the result with your rates. Use the " + L("/tools/creator-rate-calculator/", "rate calculator") + " to set out your fee, and check " + post("disclose") + " before publishing.</p>")],
        faq=faq, related=others + ["/for-creators/", "/verticals/"], posts=["scene", "howto", "rates"],
    )

# ---------------------------------------------------------------- glossary hub
GLOSS = [
    ("Formats", [
        ("Product placement", "The inclusion of a branded product, service or logo within content such as a creator video, usually in return for payment or other consideration.", "glossary"),
        ("Background placement", "A product that appears in the background of a scene, such as on a shelf or counter, without being the focus of the action.", "scene"),
        ("Brand integration", "A placement where the brand is woven into the story or action, rather than appearing only in the background.", "howto"),
        ("Virtual product placement", "A placement added digitally, often after filming, rather than by placing a physical product on set.", "ai"),
        ("In-video advertising", "Advertising shown within or around video content, including ads placed inside the scene itself.", "future"),
        ("Creator ad slot", "A place inside a creator's video where a brand can appear, such as a background surface in a scene or a sponsored segment.", "howto"),
        ("Shoppable video", "Video that lets viewers find or buy the products shown, for example through a product link or card.", "shop"),
    ]),
    ("Production", [
        ("Scene", "A continuous part of a video, often separated from others by cuts.", "scene"),
        ("Stable shot", "A shot with little camera movement, which makes placement easier.", "scene"),
        ("Occlusion", "When an object or person passes in front of the placed product.", "ai"),
        ("Contact shadow", "A soft shadow where an object meets a surface, which helps it look grounded.", "ai"),
        ("Back catalogue", "A creator's previously published videos, which may still receive views and can carry new placements.", "evergreen"),
    ]),
    ("Creators and deals", [
        ("Brand deal", "A commercial partnership between a brand and a creator.", "rates"),
        ("Sponsorship marketplace", "A platform where brands and creators find each other and arrange sponsored content.", "economy"),
        ("Flat fee", "A fixed payment for agreed work or placements.", "rates"),
        ("Usage rights", "Permission for a brand to use a creator's content beyond its original publication.", "contracts"),
        ("Exclusivity", "An agreement that a creator will not work with competing brands for a period.", "contracts"),
        ("Whitelisting", "A brand running ads through a creator's account.", "contracts"),
    ]),
    ("Disclosure", [
        ("Disclosure", "Making clear that content has a commercial relationship behind it.", "disclose"),
        ("Material connection", "A relationship between an endorser and a brand, such as payment or free products, that could affect how much weight an audience gives the endorsement.", "disclose"),
        ("Brand safety", "Protecting a brand from appearing alongside unsuitable content.", "safety"),
    ]),
    ("Measurement", [
        ("Brand lift", "A measured change in brand awareness, perception or intent linked to exposure.", "measure"),
        ("Attribution", "Identifying the touchpoints that contributed to an outcome and assigning value to them.", "attrib"),
        ("Incrementality", "The effect caused by a marketing activity beyond what would have happened anyway.", "roi"),
        ("ROI", "Return on investment, comparing value gained with cost.", "roi"),
    ]),
]
page(
    path="/glossary/", name="Glossary", chip="Glossary hub",
    title="Video Advertising and Product Placement Glossary Hub",
    desc="Plain-language definitions of video advertising, product placement, creator ad slots, brand deals, disclosure and measurement terms, linked to in-depth guides.",
    h1="Video advertising and product placement glossary",
    deck="Short definitions of the terms creators and brands meet when placing products in videos.",
    definition="This glossary hub defines common terms in video advertising, product placement and creator brand deals, and links each term to a fuller guide.",
    sections=[], faq=[
        ("What is a creator ad slot?", "A place inside a creator's video where a brand can appear, such as a background surface in a scene or a sponsored segment."),
        ("What is virtual product placement?", "A placement added digitally, often after filming, rather than by placing a physical product on set."),
        ("What is a material connection?", "A relationship between an endorser and a brand, such as payment or free products, that could affect how much weight an audience gives the endorsement."),
    ],
    related=["/for-creators/", "/for-brands/", "/platforms/", "/whitepaper/"], posts=["glossary", "ai", "disclose"],
    glossary=True,
)

# ---------------------------------------------------------------- calculator
page(
    path="/tools/creator-rate-calculator/", name="Rate calculator", chip="Free tool",
    title="Creator Rate Calculator for Brand Deals and Placements",
    desc="Free calculator for creators: work out a product placement or brand deal quote from your own base rate, videos, usage rights, exclusivity and add-ons.",
    h1="Creator rate calculator for brand deals",
    deck="Build a placement quote from your own rates. Nothing is prefilled, and the figures are yours.",
    definition="A creator rate calculator adds up a base fee per video, the number of videos, and any extra charges such as usage rights or exclusivity, to give a total quote for a brand deal.",
    sections=[], faq=[
        ("How does the calculator work out the total?", "It multiplies your base rate per video by the number of videos, then adds usage rights and exclusivity as percentages of that subtotal, plus any fixed add-ons."),
        ("What base rate should I enter?", "Your own rate. Fees vary with audience, deliverables, rights and duration; the guide to creator rates and pricing explains what shapes a deal."),
        ("Does the calculator set market rates?", "No. It only calculates from the numbers you enter, so you stay in control of your pricing."),
        ("Is my data sent anywhere?", "The calculation runs on the page from the values you type. There is no account or sign-up."),
    ],
    related=["/for-creators/", "/glossary/", "/for-brands/"], posts=["rates", "contracts", "howto"],
    calculator=True,
)


# ---------------------------------------------------------------- rendering
def crumbs(p):
    items = [("/", "Home")]
    if p.get("parent"):
        items.append(p["parent"])
    items.append((p["path"], p["name"]))
    out = []
    for i, (href, name) in enumerate(items):
        out.append(f'<a href="{href}">{e(name)}</a>' if i < len(items) - 1 else e(name))
    ld = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (h, n) in enumerate(items)]}
    return " / ".join(out), ld, items


def header():
    return """    <header class="header">
      <div class="header-inner">
        <a class="brand" href="/">
          <img class="brand-wordmark" src="/brand/wordmark.png" alt="Billboard Slots" width="1177" height="249" />
        </a>
        <nav class="nav" aria-label="Main">
          <a href="/#how">How it works</a>
          <a href="/#features">Features</a>
          <a class="nav-wp" href="/whitepaper/">Whitepaper</a>
          <a class="nav-blog" href="/blog/">Blog</a>
          <a class="nav-cta" href="/#try">Try it</a>
        </nav>
      </div>
    </header>
"""


FOOTER_LINKS = [("/#how", "How it works"), ("/#features", "Features"), ("/whitepaper/", "Whitepaper"), ("/blog/", "Blog"),
                ("/for-creators/", "For creators"), ("/for-brands/", "For brands"), ("/platforms/", "Platforms"),
                ("/verticals/", "Niches"), ("/glossary/", "Glossary"), ("/tools/", "Free tools"), ("/tools/sponsorship-calculator/", "Sponsorship calculator"), ("/tools/creator-rate-calculator/", "Rate calculator"),
                ("/#try", "Try it")]


def footer():
    links = "\n".join(f'          <a href="{h}">{e(t)}</a>' for h, t in FOOTER_LINKS)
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
    items = "\n".join(f"          <details class=\"lp-faq\"><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    return f"""        <section class="lp-faqs" aria-labelledby="faq-h">
          <h2 id="faq-h">Frequently asked questions</h2>
{items}
        </section>
"""


CALC = """        <section class="lp-calc" aria-labelledby="calc-h">
          <h2 id="calc-h">Build your quote</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields">
              <label>Currency
                <select id="rc-cur"><option value="GBP">GBP (£)</option><option value="USD">USD ($)</option><option value="EUR">EUR (€)</option></select>
              </label>
              <label>Your base rate per video
                <input id="rc-base" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 250" />
              </label>
              <label>Number of videos
                <input id="rc-videos" type="number" inputmode="numeric" min="1" step="1" placeholder="e.g. 3" />
              </label>
              <label>Usage rights fee (% of subtotal)
                <input id="rc-usage" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 20" />
              </label>
              <label>Exclusivity fee (% of subtotal)
                <input id="rc-excl" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 15" />
              </label>
              <label>Other add-ons (fixed amount)
                <input id="rc-adds" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 50" />
              </label>
              <button type="button" class="lp-reset" id="rc-reset">Clear</button>
            </div>
            <div class="lp-out" aria-live="polite">
              <dl>
                <div><dt>Subtotal (base rate × videos)</dt><dd id="rc-sub">–</dd></div>
                <div><dt>Usage rights</dt><dd id="rc-usage-out">–</dd></div>
                <div><dt>Exclusivity</dt><dd id="rc-excl-out">–</dd></div>
                <div><dt>Other add-ons</dt><dd id="rc-adds-out">–</dd></div>
                <div class="lp-total"><dt>Total quote</dt><dd id="rc-total">–</dd></div>
                <div><dt>Average per video</dt><dd id="rc-avg">–</dd></div>
              </dl>
              <p class="lp-msg" id="rc-msg">Enter your base rate and number of videos to see a quote.</p>
            </div>
          </div>
        </section>
        <section class="article-body lp-body">
          <h2>How the total is calculated</h2>
          <ul>
            <li><strong>Subtotal</strong> = base rate per video × number of videos.</li>
            <li><strong>Usage rights</strong> = subtotal × usage rights percentage. Charge this when the brand wants to reuse your video, for example in its own ads.</li>
            <li><strong>Exclusivity</strong> = subtotal × exclusivity percentage. Charge this when you agree not to work with competing brands for a period.</li>
            <li><strong>Total quote</strong> = subtotal + usage rights + exclusivity + other add-ons.</li>
          </ul>
          <p>Leave a percentage or add-on empty to count it as zero. What shapes a fee is covered in """ + post("rates") + """, and rights and exclusivity in """ + post("contracts") + """.</p>
        </section>
        <script>
        (function () {
          var ids = ['rc-base', 'rc-videos', 'rc-usage', 'rc-excl', 'rc-adds'];
          var el = function (id) { return document.getElementById(id); };
          var num = function (id) { var v = el(id).value.trim(); if (v === '') return null; var n = Number(v); return isFinite(n) ? n : NaN; };
          var fmt = function (n) { return new Intl.NumberFormat('en-GB', { style: 'currency', currency: el('rc-cur').value }).format(n); };
          var clear = function () { ['rc-sub', 'rc-usage-out', 'rc-excl-out', 'rc-adds-out', 'rc-total', 'rc-avg'].forEach(function (id) { el(id).textContent = '–'; }); };
          var run = function () {
            var base = num('rc-base'), vids = num('rc-videos'), usage = num('rc-usage'), excl = num('rc-excl'), adds = num('rc-adds');
            var msg = el('rc-msg');
            if ([base, vids, usage, excl, adds].some(function (x) { return x !== null && (isNaN(x) || x < 0); })) { clear(); msg.textContent = 'Please enter positive numbers only.'; return; }
            if (base === null || vids === null) { clear(); msg.textContent = 'Enter your base rate and number of videos to see a quote.'; return; }
            if (vids < 1 || Math.floor(vids) !== vids) { clear(); msg.textContent = 'Number of videos must be a whole number of 1 or more.'; return; }
            var sub = base * vids, u = sub * (usage || 0) / 100, x = sub * (excl || 0) / 100, a = adds || 0, total = sub + u + x + a;
            el('rc-sub').textContent = fmt(sub); el('rc-usage-out').textContent = fmt(u); el('rc-excl-out').textContent = fmt(x);
            el('rc-adds-out').textContent = fmt(a); el('rc-total').textContent = fmt(total); el('rc-avg').textContent = fmt(total / vids);
            msg.textContent = '';
          };
          ids.concat(['rc-cur']).forEach(function (id) { el(id).addEventListener('input', run); el(id).addEventListener('change', run); });
          el('rc-reset').addEventListener('click', function () { ids.forEach(function (id) { el(id).value = ''; }); run(); el('rc-base').focus(); });
        })();
        </script>
"""


def glossary_html():
    out = ['        <nav class="topic-nav" aria-label="Glossary sections">']
    for name, _ in GLOSS:
        out.append(f'          <a href="#{name.lower().replace(" ", "-")}">{e(name)}</a>')
    out.append("        </nav>")
    out.append('        <div class="article-body lp-body">')
    for name, terms in GLOSS:
        sid = name.lower().replace(" ", "-")
        out.append(f'          <h2 id="{sid}">{e(name)}</h2>\n          <dl class="lp-terms">')
        for term, d, key in terms:
            slug = POSTS[key][0]
            out.append(f'            <div class="lp-term" id="{re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")}"><dt>{e(term)}</dt><dd>{e(d)} <a href="{B}{slug}/">Read more</a></dd></div>')
        out.append("          </dl>")
    out.append("          <p>For the full A to Z list with sources, see the " + post("glossary") + ".</p>")
    out.append("        </div>")
    return "\n".join(out) + "\n"


def names():
    return {p["path"]: p["name"] for p in PAGES} | {"/whitepaper/": "Whitepaper", "/blog/": "Blog", "/": "Home"}


def render(p):
    canonical = SITE + p["path"]
    crumb_html, crumb_ld, _ = crumbs(p)
    org = {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "Billboard Slots", "url": f"{SITE}/",
           "logo": {"@type": "ImageObject", "url": f"{SITE}/icon-512.png", "width": 512, "height": 512}}
    main_type = "CollectionPage" if p.get("hub") or p.get("glossary") else ("WebApplication" if p.get("calculator") else "WebPage")
    main = {"@type": main_type, "@id": canonical + "#webpage", "url": canonical, "name": p["title"], "description": p["desc"],
            "inLanguage": "en", "isPartOf": {"@id": f"{SITE}/#website"}, "publisher": {"@id": f"{SITE}/#organization"},
            "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/og-image.png", "width": 1200, "height": 630},
            "dateModified": DATE}
    if p.get("calculator"):
        main.update({"applicationCategory": "BusinessApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
                     "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"}})
    faq = {"@type": "FAQPage", "@id": canonical + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}
    graph = [org, {"@type": "WebSite", "@id": f"{SITE}/#website", "name": "Billboard Slots", "url": f"{SITE}/", "inLanguage": "en",
                   "publisher": {"@id": f"{SITE}/#organization"}}, main, crumb_ld, faq]
    if p.get("glossary"):
        graph.append({"@type": "DefinedTermSet", "@id": canonical + "#terms", "name": p["h1"], "url": canonical,
                      "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": canonical + "#" + re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")}
                                         for _, terms in GLOSS for t, d, _ in terms]})
    ld = {"@context": "https://schema.org", "@graph": graph}
    t, d = e(p["title"]), e(p["desc"])
    parts = [f"""<!doctype html>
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
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{t}</title>
    <meta name="description" content="{d}" />
    <meta name="robots" content="index, follow, max-image-preview:large" />
    <link rel="canonical" href="{canonical}" />
    <meta property="og:type" content="website" />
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
    <script type="application/ld+json">
{json.dumps(ld, indent=2, ensure_ascii=False)}
    </script>
  </head>
  <body>
""", header()]
    parts.append(f"""    <main class="wrap lp-wrap">
      <article>
        <header class="post-head lp-head">
          <nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
          <div class="chip">{e(p["chip"])}</div>
          <h1>{e(p["h1"])}</h1>
          <p class="deck">{e(p["deck"])}</p>
        </header>
        <p class="lp-def"><strong>In short:</strong> {e(p["definition"])}</p>
""")
    if p.get("calculator"):
        parts.append(CALC)
    if p.get("glossary"):
        parts.append(glossary_html())
    if p["sections"]:
        parts.append('        <div class="article-body lp-body">\n')
        for h, body in p["sections"]:
            parts.append(f"          <h2>{e(h)}</h2>\n          {body}\n")
        parts.append("        </div>\n")
    parts.append(faq_html(p["faq"]))
    nm = names()
    parts.append('        <aside class="article-cta lp-cta">\n          <div>\n            <h2>Try Billboard Slots on your own video</h2>\n'
                 '            <p>Upload a video and a product image. Billboard Slots picks a stable scene, places the product and lets you download the finished video.</p>\n'
                 '          </div>\n          <a class="btn" href="/#try">Try Billboard Slots</a>\n        </aside>\n')
    parts.append('        <section class="lp-links" aria-labelledby="explore-h">\n          <h2 id="explore-h">Explore more</h2>\n          <ul>\n')
    for r in p["related"]:
        parts.append(f'            <li><a href="{r}">{e(nm[r])}</a></li>\n')
    for k in p["posts"]:
        slug, title = POSTS[k]
        parts.append(f'            <li><a href="{B}{slug}/">{e(title)}</a></li>\n')
    parts.append("          </ul>\n        </section>\n      </article>\n    </main>\n")
    parts.append(footer())
    return "".join(parts)


CSS = """/* Billboard Slots landing pages */
.lp-wrap { max-width: 860px; }
.lp-head h1 { overflow-wrap: anywhere; }
.lp-def { margin: 8px 0 28px; padding: 16px 18px; border-left: 4px solid #8e2fe3; background: #f7f1fa; border-radius: 0 12px 12px 0; font-size: 17px; }
.lp-body h2 { margin-top: 36px; }
.lp-steps li { margin-bottom: 10px; }
.lp-cards { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px; margin: 8px 0 20px; }
.lp-card { display: flex; flex-direction: column; gap: 6px; padding: 16px 18px; border: 1px solid var(--line); border-radius: 14px; background: #fff; text-decoration: none; color: inherit; }
.lp-card:hover { border-color: #8e2fe3; }
.lp-card strong { color: #6d1fc0; font-size: 17px; }
.lp-card span { font-size: 15px; color: var(--ink-2, #4a3d5c); }
.lp-faqs { margin: 40px 0 8px; }
.lp-faqs h2, .lp-links h2 { font-size: 24px; margin: 0 0 14px; }
.lp-faq { border: 1px solid var(--line); border-radius: 12px; background: #fff; margin-bottom: 10px; padding: 0 16px; }
.lp-faq summary { cursor: pointer; font-weight: 600; padding: 14px 0; }
.lp-faq p { margin: 0 0 14px; }
.lp-cta { margin-top: 36px; }
.lp-links { margin: 36px 0 48px; }
.lp-links ul { list-style: none; padding: 0; margin: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px 18px; }
.lp-links a { overflow-wrap: anywhere; }
.lp-terms { margin: 0 0 12px; }
.lp-term { padding: 12px 0; border-bottom: 1px solid var(--line); }
.lp-term dt { font-weight: 700; }
.lp-term dd { margin: 4px 0 0; }
.lp-calc { margin: 8px 0 24px; }
.lp-calc h2 { font-size: 24px; margin: 0 0 14px; }
.lp-calc-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 20px; }
.lp-fields { display: flex; flex-direction: column; gap: 12px; }
.lp-fields label { display: flex; flex-direction: column; gap: 6px; font-weight: 600; font-size: 15px; }
.lp-fields input, .lp-fields select { font: inherit; font-weight: 400; padding: 11px 12px; border: 1.5px solid var(--line); border-radius: 10px; background: #fff; width: 100%; min-width: 0; box-sizing: border-box; }
.lp-fields input::placeholder { color: #9a90a8; opacity: 1; }
.lp-fields input:focus, .lp-fields select:focus { outline: 2px solid #8e2fe3; outline-offset: 1px; }
.lp-reset { align-self: flex-start; font: inherit; padding: 9px 16px; border-radius: 999px; border: 1.5px solid #8e2fe3; background: #fff; color: #6d1fc0; font-weight: 600; cursor: pointer; }
.lp-out { border: 1px solid var(--line); border-radius: 14px; background: #fff; padding: 16px 18px; }
.lp-out dl { margin: 0; }
.lp-out dl > div { display: flex; justify-content: space-between; gap: 12px; padding: 9px 0; border-bottom: 1px solid var(--line); }
.lp-out dt { color: var(--ink-2, #4a3d5c); }
.lp-out dd { margin: 0; font-weight: 600; white-space: nowrap; }
.lp-out .lp-total dt, .lp-out .lp-total dd { font-weight: 800; color: #6d1fc0; font-size: 18px; }
.lp-msg { margin: 12px 0 0; font-size: 14px; color: var(--ink-2, #4a3d5c); }
.lp-msg:empty { display: none; }
@media (max-width: 700px) {
  .lp-cards, .lp-links ul, .lp-calc-grid { grid-template-columns: minmax(0, 1fr); }
}
"""


def sitemap():
    sm_path = PUB / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    existing = set(re.findall(r"<loc>(.*?)</loc>", sm))
    add = []
    for p in PAGES:
        u = SITE + p["path"]
        if u not in existing:
            add += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{DATE}</lastmod>", "  </url>"]
    if add:
        sm = sm.replace("</urlset>", "\n".join(add) + "\n</urlset>")
        sm_path.write_text(sm, encoding="utf-8")
    return len(re.findall(r"<loc>", sm))


def llms():
    lines = ["# Billboard Slots", "",
             "> Billboard Slots is an AI brand placement tool for creators and influencers (YouTubers, TikTokers, Instagram creators and streamers). It places real brand products into videos creators already made, so they can pitch sponsors and land brand deals without reshoots.",
             "", "## Main pages", "",
             f"- [Billboard Slots home]({SITE}/): place a brand product in your video",
             f"- [Whitepaper]({SITE}/whitepaper/): In-Video Product Placement as Advertising's Next Inventory Class (PDF available)"]
    for p in PAGES:
        lines.append(f"- [{p['h1']}]({SITE}{p['path']}): {p['desc']}")
    lines += ["", "## Blog", "", f"- [Blog index]({SITE}/blog/)"]
    for slug, title in POSTS.values():
        lines.append(f"- [{title}]({SITE}{B}{slug}/)")
    (PUB / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    for p in PAGES:
        assert len(p["title"]) <= 60, (p["path"], len(p["title"]), p["title"])
        assert len(p["desc"]) <= 160, (p["path"], len(p["desc"]))
        d = PUB / p["path"].strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
        print(f"{len(p['title']):3d} {len(p['desc']):3d}  {p['path']}")
    (PUB / "landing.css").write_text(CSS, encoding="utf-8")
    llms()
    print("sitemap urls:", sitemap())


if __name__ == "__main__":
    main()
