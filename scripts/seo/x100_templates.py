"""Template hub content for the Billboard Slots 100x build (used by build_100x.py)."""

# category, slug, name, summary, fields used, template text, usage notes
TEMPLATES = [
("deals", "sponsorship-contract-template", "Sponsorship Contract Template",
 "A plain-language sponsorship agreement outline for creators and brands covering deliverables, fees, usage rights, exclusivity and disclosure.",
 "Parties, deliverables, fees, timeline, usage rights, exclusivity, disclosure, approvals, payment terms, cancellation.",
 """BACKGROUND BILLBOARD SLOT SPONSORSHIP AGREEMENT

This agreement is between:
Creator: {creator}
Brand / Agency: {brand}

1. Deliverables
The Creator will feature the Brand in a background billboard slot as follows:
{deliverables}
Placement surface: [studio wall / desk setup / shelf / podcast backdrop / gaming frame / other]
Number of videos or streams: [number]
Platforms: [YouTube / TikTok / Instagram / Twitch / podcast]

2. Fee and payment
Fee: {rate}
Payment schedule: [e.g. 50% on signing, 50% on publication]
Payment terms: [e.g. within 30 days of invoice]

3. Timeline
Campaign dates: {dates}
Draft or mockup approval deadline: [date]
Publication window: [dates]

4. Creative and approvals
The Brand supplies logo or product artwork in the agreed format. The Creator shares a mockup or preview before publication. The Brand may request [number] rounds of reasonable changes.

5. Usage rights
The Brand may / may not reuse the content on its own channels. Usage period: [none / 3 months / 6 months / 12 months]. Paid amplification or whitelisting: [not included / terms].

6. Exclusivity
Category exclusivity: [none / category] for [period]. During this period the Creator will not feature competing brands in background slots.

7. Disclosure
The Creator will disclose the paid partnership clearly, using platform branded-content tools and a visible disclosure where required by applicable rules (for example FTC guidance in the US or ASA/CMA guidance in the UK).

8. Cancellation
Either party may cancel with [number] days' written notice. Work completed before cancellation is paid pro rata.

9. Signatures
Creator: ____________________  Date: __________
Brand / Agency: ______________  Date: __________

Template only, not legal advice. Have agreements reviewed where needed.""",
 ["Fill in the names, fee and dates above, then replace every square-bracket item with the agreed terms.",
  "Agree usage rights and exclusivity separately from the base fee, because both change the value of the deal.",
  "Keep a signed copy and the approved mockup together so both sides can check what was delivered."]),
("deals", "creator-media-kit-template", "Creator Media Kit Template",
 "A one-page media kit structure creators can fill in to present their channel, audience and background billboard slots to brands.",
 "Channel overview, audience, platforms, content formats, background slots offered, packages, past partners, contact.",
 """MEDIA KIT: {creator}

About the channel
[Two or three sentences on what you make, who watches and why they trust you.]
Niche: [niche]
Platforms: [YouTube / TikTok / Instagram / Twitch / podcast]

Audience
Followers / subscribers: [number]
Average views per video: [number]
Audience location: [top countries or regions]
Audience age range: [range]

Content formats
- [Long-form videos]
- [Short-form videos]
- [Live streams or podcast episodes]

Background billboard slots available
- Studio wall or backdrop: [describe position and size]
- Desk setup or shelf: [describe]
- Podcast or gaming frame: [describe]

Packages
- Single video background slot: {rate}
- Monthly background slot package: [rate]
- Add-ons: [verbal mention, pinned comment link, usage rights]

Brand interest: {brand}
Past partners: [list only partners you have worked with, with permission]

Contact
[Your business email or booking link]""",
 ["Use real numbers from your platform analytics and update them regularly.",
  "Show a mockup of each background slot so brands can picture the placement.",
  "Pair this template with the media kit generator to export a designed card."]),
("deals", "influencer-rate-card-template", "Influencer Rate Card Template",
 "A rate card layout for listing sponsored formats, background billboard slot packages and add-ons with your own prices.",
 "Formats, prices, packages, add-ons, usage rights, exclusivity, payment terms.",
 """RATE CARD: {creator}
Valid from: {dates}

Sponsored formats
- Dedicated sponsored video: [price]
- Integrated sponsor segment: [price]
- Short-form sponsored video: [price]

Background billboard slots
- Single video background slot: {rate}
- 4-video background slot package: [price]
- Monthly background slot (all uploads in the month): [price]

Add-ons
- Verbal or on-screen mention: [price]
- Link in description or pinned comment: [price]
- Usage rights for brand channels ([period]): [price]
- Paid amplification / whitelisting ([period]): [price]
- Category exclusivity ([period]): [price]

Bundles
- [Example: monthly background slot + one integrated segment]: [price]

Terms
Payment: [e.g. 50% upfront, balance on publication]
Revisions: [number] rounds included
Disclosure: paid partnerships are disclosed in line with platform and local rules.

Prepared for: {brand}""",
 ["Price from your own average views and the rates you are comfortable with.",
  "List add-ons separately so brands can build a package without renegotiating the base rate.",
  "Add a validity date so older prices are not reused months later."]),
("deals", "brand-deal-invoice-template", "Brand Deal Invoice Template",
 "An invoice layout for creators billing brands or agencies for sponsorships and background billboard slots.",
 "Invoice number, dates, parties, line items, amounts, payment details.",
 """INVOICE

From: {creator}
[Address]
[Tax / business number, if applicable]

Bill to: {brand}
[Address]
[Purchase order or campaign reference, if provided]

Invoice number: [INV-0001]
Invoice date: {dates}
Due date: [date]

Description                                             Qty     Rate       Amount
Background billboard slot: {deliverables}               [qty]   {rate}     [amount]
[Add-on: usage rights]                                  [qty]   [rate]     [amount]
[Add-on: verbal mention]                                [qty]   [rate]     [amount]

Subtotal: [amount]
Tax (if applicable): [amount]
Total due: [amount]

Payment details
[Bank / payment service details]
Payment terms: [e.g. within 30 days]

Thank you for working together.""",
 ["Use sequential invoice numbers so payments are easy to match.",
  "Reference the signed agreement or insertion order in the campaign reference line.",
  "Check whether tax needs to be shown for your location and the client's location."]),
("pitch", "cold-sponsor-pitch-email", "Cold Sponsor Pitch Email Template",
 "A short cold outreach email creators can send to brands proposing a background billboard slot.",
 "Subject line, brand intro, audience fit, slot offer, mockup, call to action.",
 """Subject: Background billboard slot idea for {brand} on {creator}

Hi {brand} partnerships team,

I'm {creator}, and I make [niche] videos for [describe audience] on [platform]. My recent videos average [average views] views.

I noticed {brand} [specific reason this brand fits your content]. I'd like to offer a background billboard slot: your product or logo placed naturally in my [studio wall / desk setup / shelf / podcast backdrop] across {deliverables}.

I've attached a mockup showing how the placement would look in my setup. Because the slot stays in frame throughout the video, viewers see the brand without an interruption.

Rate: {rate}
Timing: {dates}

Would you be open to a quick call or a look at the mockup?

Thanks,
{creator}
[Contact details]""",
 ["Personalise the reason the brand fits; generic pitches are easy to ignore.",
  "Attach a mockup from the slot preview mockup generator so the brand sees the placement.",
  "Follow up once after about a week with the follow-up email template."]),
("agency", "agency-insertion-order-template", "Agency Insertion Order Template",
 "An insertion order layout agencies can use to book creator background billboard slots for a client.",
 "Agency, client, creator, placements, flight dates, fees, approvals, reporting.",
 """INSERTION ORDER: CREATOR BACKGROUND BILLBOARD SLOTS

Agency: {creator}
Client / Brand: {brand}
Creator: [creator name and channel]
IO number: [IO-0001]
Date: [date]

Campaign
Placements: {deliverables}
Placement surface: [studio wall / desk / shelf / podcast backdrop / gaming frame]
Platforms: [platforms]
Flight dates: {dates}

Fees
Media fee: {rate}
Agency fee: [amount or percentage, if billed separately]
Total: [amount]

Creative
Artwork supplied by: [agency / client] by [date]
Mockup approval by: [date]
Rounds of changes included: [number]

Requirements
- Paid partnership disclosure on every placement
- Brand-safety requirements as agreed in the brief
- Usage rights: [terms]
- Category exclusivity: [terms]

Reporting
Metrics: [views, watch time, link clicks, codes]
Report due: [date]

Payment terms: [terms]

Agency signature: __________________  Date: __________
Creator signature: _________________  Date: __________""",
 ["Match the IO to the signed campaign brief so deliverables are identical.",
  "State who approves the mockup and by when, to avoid delays before publishing.",
  "Include reporting requirements up front so creators can capture the right metrics."]),
("legal", "usage-rights-addendum-template", "Usage Rights Addendum Template",
 "An addendum that sets out how a brand may reuse creator content featuring a background billboard slot.",
 "Parties, content covered, channels, duration, paid amplification, editing, fee.",
 """USAGE RIGHTS ADDENDUM

This addendum forms part of the agreement between:
Creator: {creator}
Brand / Agency: {brand}

1. Content covered
{deliverables}
Published on: {dates}

2. Permitted uses
The Brand may use the content on:
[ ] Brand organic social channels
[ ] Brand website
[ ] Email newsletters
[ ] Paid social advertising
[ ] Other: [describe]

3. Duration
Usage period: [3 months / 6 months / 12 months], starting {dates}.

4. Paid amplification and whitelisting
[Not included / Included for (period), run from (brand / creator) account.]

5. Editing
The Brand may not alter the placement or context in a misleading way. Edits limited to: [cropping, captions, length].

6. Credit
Credit to the Creator: [required / not required].

7. Fee
Usage rights fee: {rate}

Creator: ____________________  Date: __________
Brand / Agency: ______________  Date: __________

Template only, not legal advice.""",
 ["Keep usage rights separate from the placement fee so both sides see what is being paid for.",
  "Set an end date; open-ended usage is hard to value.",
  "Say whether paid amplification is included, since it extends reach beyond the creator's audience."]),
("deals", "podcast-sponsorship-script-template", "Podcast Sponsorship Script Template",
 "A podcast sponsorship script outline combining host-read points with background billboard slots in video podcasts.",
 "Show name, sponsor, key messages, offer code, call to action, background slot.",
 """PODCAST SPONSORSHIP SCRIPT: {creator}
Sponsor: {brand}
Episode / dates: {dates}

Opening mention (optional, 10–15 seconds)
"This episode is supported by {brand}. [One sentence on what they do.]"

Mid-roll host read (45–60 seconds)
- What {brand} is: [one line]
- Why it fits this audience: [one line]
- Key message 1: [message]
- Key message 2: [message]
- Offer: {rate}
- Call to action: [URL or code]

Background billboard slot (video podcasts)
- Placement: [backdrop panel / shelf / desk / neon sign]
- Artwork: [logo / product / campaign visual]
- On screen: throughout [segment / full episode]

Closing mention (10 seconds)
"Thanks again to {brand}. [Call to action.]"

Disclosure: say and show that the episode is sponsored where required.""",
 ["Write talking points rather than a word-for-word script so the read sounds natural.",
  "For video podcasts, plan the background slot so it stays visible behind the hosts.",
  "Use one consistent offer code or link per sponsor to track results."]),
("deals", "youtube-sponsorship-brief-template", "YouTube Sponsorship Brief Template",
 "A brief brands and agencies can send YouTube creators for background billboard slots and sponsored integrations.",
 "Brand, creator, goals, placement, key messages, do's and don'ts, timeline, budget.",
 """YOUTUBE SPONSORSHIP BRIEF

Brand: {brand}
Creator: {creator}
Campaign dates: {dates}

Campaign goal
[Awareness / product launch / traffic / sign-ups]

Deliverables
{deliverables}
Format: [16:9 long-form / Shorts / both]
Placement surface: [studio wall / desk setup / shelf / monitor banner]

Key messages
1. [Message]
2. [Message]
3. [Message]

Brand assets
[Logo files, product images, brand colours, usage guidelines]

Do's
- Keep the placement clearly visible and well lit
- Disclose the paid partnership

Don'ts
- [Competitor products in frame]
- [Claims the brand has not approved]

Approvals
Mockup review: [date]
Final review: [date or not required]

Budget
{rate}

Reporting
[Views, average view duration, link clicks, code redemptions]""",
 ["Keep key messages to three or fewer so the placement stays natural.",
  "Share brand assets in high resolution so the slot looks sharp on large screens.",
  "Ask for a mockup before filming or editing begins."]),
("deals", "tiktok-brand-deal-brief-template", "TikTok Brand Deal Brief Template",
 "A brief for TikTok and short-form brand deals using background billboard slots in vertical video.",
 "Brand, creator, goals, vertical placement, hook, messages, timeline, budget.",
 """TIKTOK / SHORT-FORM BRAND DEAL BRIEF

Brand: {brand}
Creator: {creator}
Posting dates: {dates}

Goal
[Awareness / launch / app installs / sales]

Deliverables
{deliverables}
Format: vertical 9:16
Placement surface: [background wall / shelf / desk / LED panel]

Framing notes
- Keep the slot inside the safe area, away from captions and interface buttons
- Make sure the logo is readable on a phone screen

Hook and messages
Hook idea: [first 2 seconds]
Key message: [message]
Call to action: [action]

Brand assets
[Vertical-friendly logo, product shots, colours]

Disclosure
Use the platform branded content setting and a clear disclosure.

Budget
{rate}

Reporting
[Views, watch-through, profile visits, link clicks]""",
 ["Design for vertical framing; wide logos can be cropped by the interface.",
  "Check the slot is visible in the first seconds, when many viewers decide to keep watching.",
  "Agree how many videos the slot runs across."]),
("legal", "ftc-asa-disclosure-template", "FTC and ASA Disclosure Template",
 "Ready-to-adapt disclosure wording for paid creator partnerships in the US and UK, including background billboard slots.",
 "Disclosure lines for video, captions, streams and podcasts.",
 """DISCLOSURE WORDING FOR PAID PARTNERSHIPS
Creator: {creator}
Brand: {brand}
Campaign: {deliverables}

Video (spoken)
"This video is sponsored by {brand}."
"Thanks to {brand} for sponsoring this video."

Video (on-screen text)
"Sponsored by {brand}"
"Paid partnership with {brand}"
"#ad"

Caption or description
"Ad: Paid partnership with {brand}."
"#ad #{brand}"

Live streams
Pin a comment or show an on-screen label: "Sponsored by {brand}" during sponsored segments.

Podcasts
"This episode is sponsored by {brand}."

Platform tools
Turn on the platform's paid partnership or branded content label.

Checklist
[ ] Disclosure is easy to see or hear without clicking "more"
[ ] Disclosure appears at the start of the content or sponsored section
[ ] Platform branded content setting is enabled
[ ] Wording is in the same language as the content

General guidance only, not legal advice. Check current FTC guidance (US), ASA and CMA guidance (UK) or local rules.""",
 ["Place the disclosure where viewers will notice it, not only at the end of a description.",
  "Use the platform's branded content label as well as your own wording.",
  "Background placements are still paid partnerships and should be disclosed."]),
("pitch", "sponsor-renewal-pitch-email", "Sponsor Renewal Pitch Email Template",
 "An email for creators to propose renewing a background billboard slot or sponsorship with an existing brand.",
 "Results recap, renewal offer, new package, timing.",
 """Subject: Renewing the {brand} background slot on {creator}

Hi {brand} team,

Thank you for sponsoring {deliverables}. Here's a quick recap of the campaign ({dates}):

- Videos featuring the slot: [number]
- Total views: [number]
- Link clicks or code redemptions: [number]
- Audience feedback: [short summary]

I'd love to continue the partnership. Renewal options:

1. Same package for another [period]: {rate}
2. Monthly background slot across all uploads: [rate]
3. Add-ons: [verbal mention, pinned link, usage rights]

If you're interested, I can hold the slot until [date].

Thanks,
{creator}""",
 ["Send the renewal pitch while results are fresh, ideally with a short report.",
  "Offer two or three options rather than a single price.",
  "Only include results you can back up with platform analytics."]),
("pitch", "sponsor-followup-email-template", "Sponsor Follow-Up Email Template",
 "A polite follow-up email for creators who have not heard back after a sponsorship pitch.",
 "Follow-up subject, reminder, added value, call to action.",
 """Subject: Following up: {brand} background billboard slot idea

Hi {brand} team,

I wanted to follow up on my note from {dates} about a background billboard slot for {brand} on {creator}.

To make it easy to review, here is the idea in short:
- Placement: {deliverables}
- Audience: [niche and average views]
- Rate: {rate}

I've included the mockup again in case it got buried. If the timing isn't right, I'm happy to revisit for {brand}'s next launch.

Thanks,
{creator}""",
 ["Follow up once, about a week after the first pitch.",
  "Add something useful, such as the mockup or a new idea, rather than only asking for a reply.",
  "Keep it shorter than the original pitch."]),
("legal", "exclusivity-clause-checklist", "Exclusivity Clause Checklist",
 "A checklist for reviewing exclusivity terms in creator sponsorships and background billboard slot deals.",
 "Category definition, duration, platforms, competitors, fee impact.",
 """EXCLUSIVITY CLAUSE CHECKLIST

Creator: {creator}
Brand: {brand}
Deal: {deliverables}
Dates: {dates}

Category
[ ] The exclusive category is defined clearly (e.g. "wireless headphones", not "technology")
[ ] Examples of competing brands are listed or agreed

Scope
[ ] Platforms covered are listed
[ ] Formats covered are listed (background slots, segments, posts)
[ ] It is clear whether existing deals are grandfathered

Duration
[ ] Start and end dates are stated
[ ] Any exclusivity before or after the campaign is stated

Compensation
[ ] The fee reflects the exclusivity period: {rate}
[ ] Longer exclusivity is priced separately

Other
[ ] Rules for brand mentions in unpaid content are clear
[ ] What happens if the brand ends the campaign early is stated

Notes
[Add notes]""",
 ["Narrow categories are easier to live with than broad ones.",
  "Price exclusivity as its own line so the cost is visible.",
  "Check existing partnerships before agreeing to a category."]),
("agency", "agency-brand-safety-checklist", "Agency Brand Safety Checklist",
 "A brand-safety checklist agencies can use before booking creator background billboard slots for clients.",
 "Creator review, content history, placement context, approvals, monitoring.",
 """AGENCY BRAND SAFETY CHECKLIST

Agency: {creator}
Client / Brand: {brand}
Campaign: {deliverables}
Dates: {dates}

Creator review
[ ] Recent content reviewed across all active platforms
[ ] Past sponsorships checked for conflicts with {brand}
[ ] Audience fit confirmed for the campaign goal

Placement context
[ ] Background slot location reviewed in a mockup
[ ] No competing or sensitive products visible in frame
[ ] Artwork legible on desktop and mobile

Approvals
[ ] Client approval of creator shortlist
[ ] Client approval of mockup before publication
[ ] Disclosure wording approved

Monitoring
[ ] Published content checked after going live
[ ] Comments or issues escalated to [contact]
[ ] Report delivered by [date]

Fee reference: {rate}

Notes
[Add notes]""",
 ["Review the actual frame where the slot will appear, not just the channel overall.",
  "Record approvals with dates so everyone knows what was signed off.",
  "Check published content soon after it goes live."]),
("agency", "agency-client-campaign-report-template", "Agency Client Campaign Report Template",
 "A client report layout for agencies summarising creator background billboard slot campaign results.",
 "Campaign summary, creators, results, learnings, next steps.",
 """CAMPAIGN REPORT: {brand}
Prepared by: {creator}
Campaign period: {dates}
Fee: {rate}

1. Summary
[Two or three sentences on the goal and overall outcome.]

2. Deliverables
{deliverables}

3. Creators and placements
Creator            Platform     Slot surface       Videos     Views
[Creator]          [Platform]   [Surface]          [number]   [number]
[Creator]          [Platform]   [Surface]          [number]   [number]

4. Results
- Total views: [number]
- Link clicks: [number]
- Code redemptions: [number]
- Cost per 1,000 views: [amount]

5. What worked
- [Observation]

6. Recommendations
- [Next step]

7. Next steps
[Renewal / expansion / new creators]""",
 ["Use platform analytics and tracking links for every figure.",
  "Include screenshots or mockups of the live placements.",
  "End with a clear recommendation for the next campaign."]),
]
