"""Bespoke responsive inline SVG editorial diagrams for Billboard Slots magazine articles.

Each function returns a self-contained <svg viewBox="0 0 720 340"> string in the
Billboard Slots palette (purple #8e2fe3, deep #6d1fc0, pink #f02b9e, lime #c9f23a,
orange #ffa62b, ink #221533). No external assets, crisp on desktop and 320px phones.
"""
import html

E = html.escape
P, PD, K, L, O, INK, INK2, LINE, BG = (
    "#8e2fe3", "#6d1fc0", "#f02b9e", "#c9f23a", "#ffa62b",
    "#221533", "#5d5170", "#ece3f0", "#fdfafd"
)


def _wrap(body, h=340, aria="Editorial diagram"):
    return (
        f'<svg class="ed-svg" viewBox="0 0 720 {h}" role="img" aria-label="{E(aria)}" '
        f'xmlns="http://www.w3.org/2000/svg">'
        f'<defs>'
        f'<linearGradient id="bsGrad" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0%" stop-color="{P}"/><stop offset="100%" stop-color="{K}"/></linearGradient>'
        f'<linearGradient id="bsGrad2" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{PD}"/><stop offset="100%" stop-color="{P}"/></linearGradient>'
        f'<marker id="bsArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M1 1 L9 5 L1 9 Z" fill="{P}"/></marker>'
        f'</defs>'
        f'<rect width="720" height="{h}" rx="16" fill="{BG}" stroke="{LINE}" stroke-width="1.5"/>'
        f'{body}</svg>'
    )


def _box(x, y, w, h, title, sub="", fill="#fff", stroke=LINE, tcol=INK, scol=INK2, accent=None):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    if accent:
        out += f'<rect x="{x}" y="{y}" width="{w}" height="6" rx="3" fill="{accent}"/>'
    ty = y + (32 if sub else h / 2 + 5)
    out += f'<text x="{x + w / 2:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13.5" font-weight="700" fill="{tcol}">{E(title)}</text>'
    if sub:
        lines = sub.split("|")
        for i, ln in enumerate(lines):
            out += f'<text x="{x + w / 2:.1f}" y="{ty + 18 + i * 15:.1f}" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11.5" fill="{scol}">{E(ln)}</text>'
    return out


def _arrow(x1, y1, x2, y2, col=P, dash=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2"{da} marker-end="url(#bsArr)"/>'


def _flow(nodes, caption="", aria="Flow diagram"):
    """Horizontal 4- or 5-stage pipeline diagram with sub-labels and feedback loop."""
    n = len(nodes)
    gap = 20
    pad = 24
    w = (720 - pad * 2 - gap * (n - 1)) / n
    cols = [P, K, O, PD, "#5f8f00"]
    body = ""
    for i, (t, s) in enumerate(nodes):
        x = pad + i * (w + gap)
        body += _box(x, 76, w, 152, t, s, accent=cols[i % len(cols)])
        body += f'<circle cx="{x + w / 2:.1f}" cy="52" r="14" fill="{cols[i % len(cols)]}"/><text x="{x + w / 2:.1f}" y="56.5" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="800" fill="#fff">{i + 1}</text>'
        if i < n - 1:
            body += _arrow(x + w + 2, 152, x + w + gap - 3, 152)
    if caption:
        body += f'<rect x="24" y="258" width="672" height="54" rx="12" fill="#f6ecfc" stroke="#e0d2e6"/>'
        body += f'<text x="360" y="290" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="600" fill="{PD}">{E(caption)}</text>'
    return _wrap(body, 336, aria)


def _flywheel(center_t, center_s, spokes, aria="Flywheel diagram"):
    """4-node circular flywheel diagram around a central core."""
    body = '<circle cx="360" cy="170" r="118" fill="none" stroke="#e0d2e6" stroke-width="18" stroke-dasharray="14 8"/>'
    body += '<circle cx="360" cy="170" r="68" fill="url(#bsGrad)"/>'
    body += f'<text x="360" y="164" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13.5" font-weight="800" fill="#fff">{E(center_t)}</text>'
    body += f'<text x="360" y="184" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11" fill="rgba(255,255,255,.9)">{E(center_s)}</text>'
    pos = [(26, 28, P), (484, 28, K), (484, 214, O), (26, 214, PD)]
    for (t, s), (x, y, col) in zip(spokes, pos):
        body += _box(x, y, 210, 96, t, s, accent=col)
    body += _arrow(238, 76, 480, 76, P, "5 4")
    body += _arrow(588, 126, 588, 210, K, "5 4")
    body += _arrow(480, 262, 240, 262, O, "5 4")
    body += _arrow(130, 210, 130, 128, PD, "5 4")
    return _wrap(body, 340, aria)


def _matrix(x_label, y_label, quads, aria="Comparison matrix"):
    """2x2 strategic positioning matrix."""
    body = (
        f'<line x1="80" y1="30" x2="80" y2="290" stroke="{INK}" stroke-width="2"/>'
        f'<line x1="80" y1="290" x2="684" y2="290" stroke="{INK}" stroke-width="2"/>'
        f'<line x1="382" y1="30" x2="382" y2="290" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="6 4"/>'
        f'<line x1="80" y1="160" x2="684" y2="160" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="6 4"/>'
        f'<text x="382" y="318" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12.5" font-weight="700" fill="{INK}">{E(x_label)}</text>'
        f'<text x="28" y="162" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12.5" font-weight="700" fill="{INK}" transform="rotate(-90 28 162)">{E(y_label)}</text>'
    )
    coords = [(96, 42, "#fff", LINE, P), (398, 42, "#f6ecfc", P, K), (96, 174, "#fff", LINE, O), (398, 174, "#fff", LINE, PD)]
    for (t, s), (x, y, fl, st, ac) in zip(quads, coords):
        body += _box(x, y, 272, 104, t, s, fill=fl, stroke=st, accent=ac)
    return _wrap(body, 340, aria)


def _layers(layers, aria="Layered architecture diagram"):
    """Stacked horizontal architecture / pyramid layers."""
    body = ""
    cols = [PD, P, K, O, "#5f8f00"]
    n = len(layers)
    h = 48
    gap = 10
    top = 24
    for i, (t, s) in enumerate(layers):
        inset = i * 24
        y = top + i * (h + gap)
        w = 660 - inset * 2
        x = 30 + inset
        body += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{cols[i % len(cols)]}" opacity="0.93"/>'
        body += f'<text x="{x + 18}" y="{y + 21}" font-family="Inter,system-ui,sans-serif" font-size="13.5" font-weight="800" fill="#fff">{E(t)}</text>'
        body += f'<text x="{x + 18}" y="{y + 38}" font-family="Inter,system-ui,sans-serif" font-size="11.5" fill="rgba(255,255,255,.92)">{E(s)}</text>'
    return _wrap(body, top + n * (h + gap) + 18, aria)


def _retention_curve():
    """Custom SVG comparing viewer retention: in-scene video background slot vs mid-roll ad break."""
    body = (
        f'<text x="360" y="34" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="14" font-weight="800" fill="{INK}">Viewer Retention Shape: Background Slot vs. Mid-Roll Interruption</text>'
        f'<line x1="76" y1="60" x2="76" y2="268" stroke="{INK}" stroke-width="2"/>'
        f'<line x1="76" y1="268" x2="680" y2="268" stroke="{INK}" stroke-width="2"/>'
        f'<rect x="290" y="64" width="110" height="202" fill="#f6ecfc" opacity="0.85"/>'
        f'<text x="345" y="82" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="700" fill="{PD}">AD WINDOW</text>'
        # Flat gentle curve for background placement
        f'<path d="M76 92 C190 98, 280 108, 400 116 S580 132, 676 144" fill="none" stroke="{P}" stroke-width="4" stroke-linecap="round"/>'
        # Sharp drop curve for mid-roll break
        f'<path d="M76 96 C190 102, 265 112, 290 118 L314 212 L400 206 C490 212, 580 224, 676 236" fill="none" stroke="{K}" stroke-width="3.5" stroke-dasharray="7 5" stroke-linecap="round"/>'
        f'<circle cx="480" cy="123" r="6" fill="{P}"/><text x="494" y="120" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="700" fill="{PD}">In-scene background slot</text>'
        f'<text x="494" y="135" font-family="Inter,system-ui,sans-serif" font-size="11" fill="{INK2}">No interruption; story continues</text>'
        f'<circle cx="420" cy="208" r="6" fill="{K}"/><text x="434" y="205" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="700" fill="{K}">Interruptive mid-roll break</text>'
        f'<text x="434" y="220" font-family="Inter,system-ui,sans-serif" font-size="11" fill="{INK2}">Skip-forward &amp; drop-off spike</text>'
        f'<text x="378" y="302" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="600" fill="{INK2}">Video Timeline (0% to 100%)</text>'
        f'<text x="30" y="166" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="600" fill="{INK2}" transform="rotate(-90 30 166)">Audience Retention</text>'
    )
    return _wrap(body, 328, "Conceptual retention curve comparing an in-scene background placement against an interruptive mid-roll break")


def _vertical_916():
    """Custom SVG blueprint for 9:16 portrait video safe zones and 0-3s audio/visual hook."""
    body = (
        f'<rect x="52" y="28" width="166" height="284" rx="22" fill="#170733" stroke="{P}" stroke-width="3"/>'
        f'<rect x="64" y="46" width="142" height="36" rx="8" fill="rgba(240,43,158,.25)" stroke="{K}" stroke-dasharray="4 3"/>'
        f'<text x="135" y="68" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10.5" font-weight="700" fill="#fff">TOP UI MARGIN</text>'
        f'<rect x="64" y="92" width="106" height="128" rx="10" fill="rgba(201,242,58,.22)" stroke="{L}" stroke-width="2"/>'
        f'<text x="117" y="148" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11.5" font-weight="800" fill="{L}">SAFE FOCAL</text>'
        f'<text x="117" y="165" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11.5" font-weight="800" fill="{L}">PRODUCT ZONE</text>'
        f'<rect x="176" y="128" width="30" height="92" rx="6" fill="rgba(255,166,43,.28)" stroke="{O}"/>'
        f'<text x="191" y="177" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="9" font-weight="700" fill="#fff" transform="rotate(-90 191 177)">ICONS</text>'
        f'<rect x="64" y="230" width="142" height="68" rx="8" fill="rgba(240,43,158,.25)" stroke="{K}" stroke-dasharray="4 3"/>'
        f'<text x="135" y="268" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10.5" font-weight="700" fill="#fff">CAPTIONS &amp; CTA</text>'
        + _box(264, 34, 424, 78, "0.0s - 1.0s: Visual Pattern Interrupt + Sound Cue", "Full-bleed 9:16 portrait motion opens immediately with voice or sonic hook", accent=P)
        + _box(264, 130, 424, 78, "1.0s - 3.0s: Contextual Product Reveal in Safe Zone", "Keep brand visual centered left of right-hand icons and above captions", accent=K)
        + _box(264, 226, 424, 78, "3.0s+: Native Story Payoff + Clickable Destination", "Sound-on pacing holds watch time while visual slot stays readable", accent=O)
    )
    return _wrap(body, 340, "9:16 vertical video safe-zone and sound-on hook blueprint")


def _anamorphic_3d():
    """Custom SVG showing forced-perspective L-shaped curved 3D DOOH geometry."""
    body = (
        f'<polygon points="120,60 270,96 270,256 120,224" fill="#1b0a3a" stroke="{P}" stroke-width="2.5"/>'
        f'<polygon points="270,96 420,60 420,224 270,256" fill="#2d0f5e" stroke="{K}" stroke-width="2.5"/>'
        f'<rect x="215" y="128" width="110" height="72" rx="10" fill="url(#bsGrad)" stroke="{L}" stroke-width="2.5"/>'
        f'<text x="270" y="162" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="800" fill="#fff">3D DEPTH</text>'
        f'<text x="270" y="178" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10.5" fill="{L}">ILLUSION</text>'
        f'<circle cx="270" cy="300" r="14" fill="{O}"/><text x="270" y="304" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="10" font-weight="800" fill="#fff">EYE</text>'
        f'<line x1="270" y1="286" x2="128" y2="224" stroke="{O}" stroke-width="1.8" stroke-dasharray="5 4"/>'
        f'<line x1="270" y1="286" x2="412" y2="224" stroke="{O}" stroke-width="1.8" stroke-dasharray="5 4"/>'
        f'<text x="270" y="328" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11.5" font-weight="700" fill="{INK}">Sweet-Spot Street Corner Camera Angle</text>'
        + _box(462, 46, 228, 76, "1. Curved / L-Corner LED", "Two perpendicular planes|hide the flat screen edge", accent=P)
        + _box(462, 138, 228, 76, "2. Dark Frame & Shadow", "Fake border makes objects|appear to break the glass", accent=K)
        + _box(462, 230, 228, 76, "3. Phone Camera Capture", "Best angle matches where|pedestrians film for social", accent=O)
    )
    return _wrap(body, 344, "Forced-perspective geometry of a 3D anamorphic corner billboard")


def _three_sec_glance():
    """Custom SVG showing 3-second billboard visual hierarchy and reading distance."""
    body = (
        f'<rect x="44" y="42" width="430" height="206" rx="14" fill="#170733" stroke="{P}" stroke-width="3"/>'
        f'<rect x="64" y="64" width="210" height="96" rx="10" fill="rgba(255,255,255,.08)" stroke="{L}" stroke-width="1.5"/>'
        f'<text x="169" y="106" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="22" font-weight="800" fill="#fff">7 WORDS MAX</text>'
        f'<text x="169" y="132" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" fill="{L}">High-contrast sans serif</text>'
        f'<rect x="292" y="64" width="162" height="162" rx="10" fill="url(#bsGrad)"/>'
        f'<text x="373" y="138" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="14" font-weight="800" fill="#fff">SINGLE HERO</text>'
        f'<text x="373" y="158" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" fill="rgba(255,255,255,.9)">VISUAL / PRODUCT</text>'
        f'<rect x="64" y="176" width="210" height="50" rx="10" fill="{O}"/>'
        f'<text x="169" y="206" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="14" font-weight="800" fill="#170733">BRAND MARK + 1 URL</text>'
        + _box(496, 42, 194, 62, "Second 1: Spot", "Color contrast & hero shape", accent=P)
        + _box(496, 114, 194, 62, "Second 2: Read", "Short headline, no clutter", accent=K)
        + _box(496, 186, 194, 62, "Second 3: Remember", "Brand lockup & clear cue", accent=O)
        + f'<text x="360" y="294" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12.5" font-weight="600" fill="{INK2}">Rule of thumb: if it takes longer than 3 seconds to read at arm&#39;s length, cut half the copy.</text>'
    )
    return _wrap(body, 324, "Three-second billboard visual hierarchy diagram")


DIAGRAMS = {
    "dooh-ecosystem": lambda: _flow([
        ("Advertiser / Agency", "Creative, budget,|geo & time rules"),
        ("DOOH DSP", "Automated bidding|& trigger logic"),
        ("Supply / SSP", "Screen networks &|creator slot pools"),
        ("LED & Video Slots", "Public screens &|clickable video ads"),
    ], "Modern DOOH unites street-level LED networks with clickable digital video billboard slots.", "DOOH advertising ecosystem diagram"),
    "pdooh-triggers": lambda: _flow([
        ("Live Data Feed", "Weather, traffic,|scores, inventory"),
        ("Decision Engine", "Matches trigger|to creative rule"),
        ("Dynamic Swap", "Updates headline,|offer, or product"),
        ("Contextual Play", "Right message at|the right moment"),
    ], "Programmatic DOOH replaces static monthly posters with data-triggered creative plays.", "Programmatic DOOH real-time trigger workflow"),
    "three-second-glance": _three_sec_glance,
    "iconic-screens-scale": lambda: _flywheel(
        "LANDMARK", "EARNED REACH",
        [
            ("Physical Scale", "Curved LED dominance|at high-footfall hubs"),
            ("Camera Capture", "Tourists & locals film|the landmark moment"),
            ("Social Sharing", "Clips spread across|TikTok, Reels, Shorts"),
            ("Brand Prestige", "Cultural authority lifts|search & conversion"),
        ], "Iconic billboard amplification flywheel"
    ),
    "anamorphic-3d": _anamorphic_3d,
    "ooh-attribution": lambda: _flow([
        ("Exposed Audience", "Billboard viewing|zone or video slot"),
        ("Bridge Signal", "QR scan, vanity URL,|or branded search"),
        ("Control Match", "Compare exposed vs.|unexposed regions"),
        ("Verified Lift", "Footfall, web visits,|and sales impact"),
    ], "Strong OOH measurement pairs direct-response cues with geo-lift or branded-search baselines.", "OOH-to-mobile attribution pipeline"),
    "slots-vs-ooh": lambda: _matrix(
        "Launch Speed & Direct Clickability  ->",
        "Budget Efficiency & Testing Agility  ->",
        [
            ("Static OOH Posters", "Long lead times, fixed|4-week minimums, no click"),
            ("Digital Billboard Slots", "Instant launch, clickable|destination, rolling showcase"),
            ("Landmark Spectaculars", "High prestige & budget,|months of booking lead"),
            ("Programmatic DOOH", "Flexible dayparting,|still non-clickable on street"),
        ], "Comparison matrix of Digital Billboard Slots vs Traditional OOH"
    ),
    "spin-flywheel": lambda: _flywheel(
        "BILLBOARD", "SLOTS LOOP",
        [
            ("1. Unlimited Spins", "Visitors play 24/7|on the live arcade"),
            ("2. Win a Slot", "Winners unlock a live|clickable billboard slot"),
            ("3. Launch Creative", "Upload video or image|into the rolling 100"),
            ("4. More Eyeballs", "Fresh ads draw clicks,|shares & new players"),
        ], "Spin-to-win interactive billboard flywheel"
    ),
    "back-catalog-loop": lambda: _flow([
        ("Evergreen Library", "Published tutorials,|reviews & vlogs"),
        ("Scene Detection", "Finds stable surfaces|with clean lighting"),
        ("Dynamic Slot", "Places current brand|without re-filming"),
        ("Recurring Yield", "Old views generate|fresh ad revenue"),
    ], "Back-catalog placement turns past creator production work into renewable ad inventory.", "Evergreen back-catalog video monetization workflow"),
    "agency-workflow": lambda: _flow([
        ("Campaign Brief", "KPIs, target niches|& geo priorities"),
        ("Inventory Mix", "Pair DOOH cities with|creator video slots"),
        ("Asset Delivery", "9:16 portrait video|with clean sound"),
        ("Unified Report", "Clicks, search lift|& attentive seconds"),
    ], "Agencies combine physical DOOH reach with clickable creator billboard slots under one brief.", "Agency multi-channel media buying workflow"),
    "background-vs-midroll": _retention_curve,
    "attention-pyramid": lambda: _layers([
        ("1. Served Impressions", "Ad request fires in an auction or playlist"),
        ("2. Viewable Impressions", "Pixels enter viewport for minimum MRC threshold"),
        ("3. Eyes-On Fixation", "Viewer actually looks toward the creative surface"),
        ("4. Active Attentive Seconds", "Sustained visual focus that drives brand encoding"),
        ("5. Memory & Action", "Mental availability, branded search, and purchase lift"),
    ], "Attention economy funnel from served impressions to memory encoding"),
    "contextual-signals": lambda: _flow([
        ("Visual Scene", "Objects, setting,|and lighting mood"),
        ("Spoken Context", "Transcript topics|& creator expertise"),
        ("Audience Intent", "Why the viewer|chose this video"),
        ("Cookie-Free Fit", "High relevance with|zero tracking cookies"),
    ], "In-scene contextual placement aligns with viewer intent without third-party tracking.", "Post-cookie contextual video placement signals"),
    "vertical-916-safe": _vertical_916,
    "mental-availability": lambda: _flywheel(
        "BRAND", "SALIENCE",
        [
            ("Category Entry", "Buyer hits a real-life|need or trigger moment"),
            ("Visual Memory", "Repeated billboard &|video cues resurface"),
            ("Direct Search", "Buyer types brand name|instead of generic term"),
            ("Zero-Click Lift", "Organic conversion|without ad-click friction"),
        ], "Zero-click mental availability brand-building loop"
    ),
    "stepps-viral": lambda: _layers([
        ("Social Currency & Public Visibility", "People share campaigns that make them look sharp and in-the-know"),
        ("Triggers & Practical Value", "Everyday environmental cues and genuinely useful takeaways spark recall"),
        ("High-Arousal Emotion", "Awe, humor, and surprise drive sharing far more than passive approval"),
        ("Trojan-Horse Stories", "Wrap the brand inside a narrative people cannot retell without naming it"),
    ], "Jonah Berger STEPPS framework for viral campaign shareability"),
    "billboard-social-flywheel": lambda: _flywheel(
        "STREET TO", "FEED LOOP",
        [
            ("1. Physical Hook", "Witty, bold, or 3D|street-level execution"),
            ("2. Pocket Cameras", "Passersby snap photos|and 9:16 video clips"),
            ("3. Social Debate", "Comments & stitches|multiply organic reach"),
            ("4. Earned Press", "Trade & culture blogs|amplify the stunt"),
        ], "Billboard-to-social viral amplification flywheel"
    ),
    "fooh-vs-dooh": lambda: _matrix(
        "Social Shareability & Creative Freedom  ->",
        "Physical Trust & Real-World Footfall  ->",
        [
            ("Static Roadside OOH", "Reliable local reach,|lower viral ceiling"),
            ("Landmark 3D DOOH", "Real physical presence|plus massive social capture"),
            ("CGI / FOOH Stunts", "No street permit needed,|purely feed-native spectacle"),
            ("Creator Video Slots", "Real human context +|direct clickable destination"),
        ], "Comparison matrix of FOOH, DOOH, and Creator Video Slots"
    ),
    "meme-velocity": lambda: _flow([
        ("Early Spark", "Niche creator audio|or visual format rises"),
        ("Brand Window", "24-72h to ship native|on-brand participation"),
        ("Peak Saturation", "Feeds flood; copycats|lose engagement"),
        ("Afterglow", "Evergreen brand cues|keep paying dividends"),
    ], "Speed and restraint decide whether meme marketing earns organic shares or eye-rolls.", "Cultural velocity and meme marketing timeline"),
    "first-3-seconds": lambda: _flow([
        ("0.0s - 0.8s", "Visual motion change|before thumb scrolls"),
        ("0.8s - 2.0s", "Clear curiosity gap|or stakes statement"),
        ("2.0s - 3.0s", "Audio rhythm locks|viewer into story"),
        ("Loop Payoff", "Clean ending invites|rewatch & share"),
    ], "Retention in short-form video is won or lost before the third second finishes.", "First three seconds short-form hook pacing timeline"),
    "film-clearance": lambda: _flow([
        ("Script Breakdown", "Identify natural|product touchpoints"),
        ("Brand & Agency Pitch", "Match props, wardrobe,|vehicles & venues"),
        ("Legal Clearance", "Usage rights, release|& depiction terms"),
        ("Set & Final Cut", "Prop master shoots;|placement survives edit"),
    ], "Hollywood product placement begins months before cameras roll and depends on the final edit.", "Film product placement deal and clearance workflow"),
    "reverse-placement": lambda: _flow([
        ("Fictional Creation", "Story invents a vivid|in-world brand or prop"),
        ("Audience Obsession", "Fans quote, cosplay|& search for the item"),
        ("IP & Trademark", "Studio or partner|licenses retail rights"),
        ("Real-World Launch", "Built-in demand skips|cold brand awareness"),
    ], "Reverse product placement flips traditional advertising by proving cultural demand before manufacturing.", "Reverse product placement lifecycle"),
    "cinema-categories": lambda: _layers([
        ("Automotive (Hero Action & Character Identity)", "Cars carry chases, arrivals, and status without needing spoken ad copy"),
        ("Consumer Tech (Plot Utility & Modern Realism)", "Phones, laptops, and wearables sit naturally inside every contemporary scene"),
        ("Food & Beverage (Social Rituals & Background Tables)", "Cans, bottles, and coffee cups anchor dialogue scenes across genres"),
    ], "Top three cinema product placement categories and why they fit film scenes"),
    "streaming-localization": lambda: _flow([
        ("Master Shoot", "Film clean hero scene|with neutral surface"),
        ("Regional Deals", "Sell separate brands|for US, UK, EU, APAC"),
        ("Virtual Insertion", "Match lighting, grain|& camera tracking"),
        ("Global Streams", "Each market sees a|locally relevant brand"),
    ], "Post-production virtual placement multiplies one streaming scene across regional sponsors.", "Streaming originals global localization pipeline"),
    "indie-financing": lambda: _layers([
        ("1. Cash Brand Integration Fees", "Direct production funding tied to agreed screen time and deliverables"),
        ("2. Below-the-Line In-Kind Offsets", "Vehicles, wardrobe, tech gear, catering, and real locations cut cash burn"),
        ("3. Co-Marketing & Distribution Lift", "Brand social channels and retail displays promote the premiere"),
    ], "Independent film brand integration funding stack"),
}


def render_diagram(diagram_id):
    if diagram_id not in DIAGRAMS:
        raise KeyError(f"Unknown diagram_id: {diagram_id}")
    return DIAGRAMS[diagram_id]()
