#!/usr/bin/env python3
"""Generate the Billboard Slots blog hero illustrations (SVG -> WebP/JPEG).

Each post gets a unique editorial illustration built from geometric motifs in the
brand palette. No text and no third-party logos. Output: client/public/blog/img/<slug>/
  hero-1600.webp, hero-800.webp (16:9) and og.jpg (1200x630).
Run: python3 scripts/blog/gen_heroes.py   (needs Playwright Chromium + Pillow)
"""
import io, math, random, re, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "scripts" / "blog" / "posts"
OUT = ROOT / "client" / "public" / "blog" / "img"
P, K, L, O, W = "#8E2FE3", "#F02B9E", "#C9F23A", "#FFA62B", "#FFFFFF"
ACC = [P, K, L, O]
BGS = [("#170733", "#3a0f6e"), ("#22072b", "#5b1150"), ("#0d0a26", "#26104f"), ("#1b0a3a", "#4a1a7a")]

def panel(x, y, w, h, r=22, fill="url(#glass)", stroke="rgba(255,255,255,.22)", extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2" {extra}/>'

def lines(x, y, w, n, gap=22, col="rgba(255,255,255,.35)", rnd=None):
    out = ""
    for i in range(n):
        ww = w * (0.55 + 0.45 * (rnd.random() if rnd else 1)) if i else w * 0.7
        out += f'<rect x="{x}" y="{y+i*gap}" width="{ww:.0f}" height="9" rx="4.5" fill="{col}"/>'
    return out

def scene(x, y, w, h, a, b, rnd):
    """A small 'video frame': sky gradient, sun, hills and a product on a surface."""
    cid = f"c{rnd.randint(0,10**8)}"
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#sky)"/>'
            f'<circle cx="{x+w*0.74}" cy="{y+h*0.32}" r="{h*0.16}" fill="{O}" opacity=".9"/>'
            f'<path d="M{x} {y+h*0.72} Q{x+w*0.3} {y+h*0.5} {x+w*0.55} {y+h*0.68} T{x+w} {y+h*0.62} V{y+h} H{x}Z" fill="{a}" opacity=".85"/>'
            f'<rect x="{x}" y="{y+h*0.8}" width="{w}" height="{h*0.2}" fill="#1a0b33" opacity=".55"/>'
            + can(x + w * 0.3, y + h * 0.8, h * 0.0042, b) + '</g>')

def can(cx, base, s, col):
    w, h = 60 * s, 110 * s
    return (f'<ellipse cx="{cx}" cy="{base}" rx="{w*0.75}" ry="{w*0.18}" fill="#000" opacity=".35"/>'
            f'<rect x="{cx-w/2}" y="{base-h}" width="{w}" height="{h}" rx="{w*0.12}" fill="url(#metal)"/>'
            f'<rect x="{cx-w/2}" y="{base-h*0.68}" width="{w}" height="{h*0.38}" fill="{col}"/>'
            f'<ellipse cx="{cx}" cy="{base-h}" rx="{w/2}" ry="{w*0.14}" fill="#e9e3f2"/>')

def bottle(cx, base, s, col):
    w, h = 64 * s, 150 * s
    return (f'<ellipse cx="{cx}" cy="{base}" rx="{w*0.8}" ry="{w*0.18}" fill="#000" opacity=".35"/>'
            f'<path d="M{cx-w/2} {base} V{base-h*0.6} Q{cx-w/2} {base-h*0.75} {cx-w*0.18} {base-h*0.82} V{base-h} H{cx+w*0.18} V{base-h*0.82} Q{cx+w/2} {base-h*0.75} {cx+w/2} {base-h*0.6} V{base} Z" fill="url(#metal)"/>'
            f'<rect x="{cx-w/2}" y="{base-h*0.5}" width="{w}" height="{h*0.26}" fill="{col}"/>'
            f'<rect x="{cx-w*0.2}" y="{base-h*1.04}" width="{w*0.4}" height="{h*0.07}" rx="3" fill="{col}"/>')

# ---- motifs: each draws around (0,0) at roughly 420px scale ----
def m_phone(r, a, b):
    return (panel(-130, -240, 260, 480, 38, "#120626", "rgba(255,255,255,.35)") + scene(-112, -205, 224, 300, a, b, r) +
            f'<circle cx="0" cy="-55" r="38" fill="rgba(255,255,255,.88)"/><path d="M-12 -75 L22 -55 L-12 -35Z" fill="{P}"/>'
            f'<rect x="-100" y="120" width="200" height="8" rx="4" fill="rgba(255,255,255,.2)"/><rect x="-100" y="120" width="{r.randint(70,160)}" height="8" rx="4" fill="{b}"/>'
            + lines(-100, 150, 200, 3, 22, rnd=r) + '<rect x="-30" y="-228" width="60" height="9" rx="4.5" fill="rgba(255,255,255,.3)"/>')

def m_tv(r, a, b):
    return (panel(-300, -190, 600, 360, 26, "#120626", "rgba(255,255,255,.35)") + scene(-278, -170, 556, 320, a, b, r) +
            f'<rect x="-30" y="170" width="60" height="50" fill="#2b1450"/><rect x="-140" y="218" width="280" height="14" rx="7" fill="#3a1d66"/>')

def m_billboard(r, a, b):
    return (f'<rect x="-150" y="80" width="16" height="200" fill="#3a1d66"/><rect x="134" y="80" width="16" height="200" fill="#3a1d66"/>' +
            panel(-260, -150, 520, 240, 14, "#120626", "rgba(255,255,255,.4)") + scene(-245, -136, 490, 212, a, b, r) +
            ''.join(f'<circle cx="{-200+i*100}" cy="-165" r="7" fill="{L}"/>' for i in range(5)))

def m_chart(r, a, b):
    out = panel(-260, -200, 520, 400)
    vals = sorted(r.sample(range(60, 300), 6))
    for i, v in enumerate(vals):
        out += f'<rect x="{-220+i*76}" y="{160-v}" width="48" height="{v}" rx="8" fill="{ACC[i%4]}" opacity=".92"/>'
    pts = " ".join(f"{-196+i*76},{150-v-30}" for i, v in enumerate(vals))
    out += f'<polyline points="{pts}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    out += "".join(f'<circle cx="{-196+i*76}" cy="{150-v-30}" r="8" fill="#fff"/>' for i, v in enumerate(vals))
    return out

def m_funnel(r, a, b):
    out = ""
    for i, c in enumerate([P, K, O, L]):
        t, bt = 240 - i * 50, 200 - i * 50
        y = -170 + i * 92
        out += f'<path d="M{-t} {y} H{t} L{bt} {y+76} H{-bt} Z" fill="{c}" opacity=".92"/>'
    return out + f'<circle cx="0" cy="230" r="22" fill="#fff"/>'

def m_donut(r, a, b):
    pct = r.randint(55, 80) / 100
    C = 2 * math.pi * 120
    return (panel(-190, -190, 380, 380) + f'<circle r="120" fill="none" stroke="rgba(255,255,255,.15)" stroke-width="44"/>'
            f'<circle r="120" fill="none" stroke="{a}" stroke-width="44" stroke-dasharray="{C*pct:.0f} {C:.0f}" transform="rotate(-90)" stroke-linecap="round"/>'
            f'<circle r="120" fill="none" stroke="{b}" stroke-width="44" stroke-dasharray="{C*0.12:.0f} {C:.0f}" transform="rotate({-90+360*pct+14:.0f})" stroke-linecap="round"/>'
            f'<circle r="54" fill="rgba(255,255,255,.12)"/>')

def m_cards(r, a, b):
    out = ""
    for i, (dx, rot, c) in enumerate([(-170, -9, K), (170, 9, O), (0, 0, a)]):
        out += f'<g transform="translate({dx} {abs(dx)*0.15}) rotate({rot})">' + panel(-120, -170, 240, 340, 24, "#1d0b3a", "rgba(255,255,255,.3)")
        out += f'<circle cx="0" cy="-80" r="52" fill="{c}"/><circle cx="0" cy="-92" r="20" fill="rgba(255,255,255,.85)"/><path d="M-32 -48 Q0 -82 32 -48Z" fill="rgba(255,255,255,.85)"/>'
        out += lines(-80, 10, 160, 4, 26, rnd=r) + f'<rect x="-80" y="120" width="160" height="30" rx="15" fill="{c}" opacity=".8"/></g>'
    return out

def m_shield(r, a, b):
    return (f'<path d="M0 -230 L190 -160 V10 Q190 160 0 240 Q-190 160 -190 10 V-160 Z" fill="url(#gA)" stroke="rgba(255,255,255,.4)" stroke-width="3"/>'
            f'<path d="M0 -180 L145 -126 V10 Q145 125 0 190 Q-145 125 -145 10 V-126 Z" fill="rgba(255,255,255,.08)"/>'
            f'<path d="M-70 0 L-20 50 L80 -60" fill="none" stroke="{L}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>')

def m_doc(r, a, b):
    return (f'<g transform="rotate(-6)">' + panel(-170, -230, 340, 460, 18, "#f7f1fb", "rgba(255,255,255,.6)") +
            f'<rect x="-130" y="-190" width="140" height="18" rx="9" fill="{P}"/>' + lines(-130, -140, 260, 9, 30, "#d4c3e3", r) +
            f'<path d="M-120 170 q20 -30 40 0 t40 0 t40 -10" fill="none" stroke="{P}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="100" cy="165" r="38" fill="{K}"/><circle cx="100" cy="165" r="24" fill="none" stroke="#fff" stroke-width="4"/></g>')

def m_steps(r, a, b):
    out = '<path d="M-300 120 C-200 120 -200 -20 -100 -20 S0 100 100 100 S200 -120 300 -120" fill="none" stroke="rgba(255,255,255,.45)" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>'
    for i, (x, y) in enumerate([(-300, 120), (-100, -20), (100, 100), (300, -120)]):
        out += f'<circle cx="{x}" cy="{y}" r="58" fill="{ACC[i]}"/><circle cx="{x}" cy="{y}" r="22" fill="rgba(255,255,255,.9)"/>'
    return out

def m_film(r, a, b):
    out = f'<g transform="rotate(-8)">' + f'<rect x="-340" y="-120" width="680" height="240" rx="10" fill="#120626" stroke="rgba(255,255,255,.3)" stroke-width="2"/>'
    for i in range(17):
        out += f'<rect x="{-325+i*40}" y="-108" width="20" height="16" rx="3" fill="rgba(255,255,255,.55)"/><rect x="{-325+i*40}" y="92" width="20" height="16" rx="3" fill="rgba(255,255,255,.55)"/>'
    for i in range(3):
        out += scene(-320 + i * 216, -78, 200, 156, [P, K, a][i], [L, O, b][i], r)
    return out + "</g>"

def m_clapper(r, a, b):
    stripes = "".join(f'<path d="M{-200+i*80} -150 l40 0 l-30 60 l-40 0Z" fill="{["#fff", K][i%2]}"/>' for i in range(6))
    return (f'<g transform="rotate(-14 -200 -90)"><rect x="-210" y="-160" width="420" height="70" rx="8" fill="#1d0b3a"/>{stripes}</g>'
            + panel(-210, -80, 420, 280, 14, "#1d0b3a", "rgba(255,255,255,.35)") + lines(-170, -30, 340, 4, 40, "rgba(255,255,255,.3)", r)
            + f'<circle cx="150" cy="150" r="22" fill="{L}"/>')

def m_timeline(r, a, b):
    out = '<rect x="-340" y="-4" width="680" height="8" rx="4" fill="rgba(255,255,255,.4)"/>'
    for i in range(5):
        x = -300 + i * 150; up = i % 2 == 0
        out += f'<circle cx="{x}" cy="0" r="18" fill="{ACC[i%4]}"/>' + panel(x - 60, -190 if up else 50, 120, 140, 12, "rgba(255,255,255,.08)")
        out += f'<rect x="{x-44}" y="{(-170 if up else 70)}" width="88" height="56" rx="8" fill="{ACC[(i+1)%4]}" opacity=".85"/>' + lines(x - 44, (-100 if up else 140), 88, 2, 20, rnd=r)
    return out

def m_scales(r, a, b):
    return (f'<rect x="-8" y="-200" width="16" height="380" fill="#e6dcf2"/><rect x="-120" y="170" width="240" height="22" rx="11" fill="#e6dcf2"/>'
            f'<g transform="rotate(-7)"><rect x="-260" y="-190" width="520" height="12" rx="6" fill="#e6dcf2"/>'
            f'<path d="M-230 -180 L-300 -20 M-230 -180 L-160 -20 M230 -180 L160 -20 M230 -180 L300 -20" stroke="rgba(255,255,255,.6)" stroke-width="3"/>'
            f'<path d="M-310 -20 H-150 Q-230 50 -310 -20Z" fill="{K}"/><path d="M150 -20 H310 Q230 50 150 -20Z" fill="{L}"/></g>'
            f'<circle cx="0" cy="-200" r="22" fill="{O}"/>')

def m_controller(r, a, b):
    return (f'<path d="M-260 -60 Q-260 -130 -180 -130 H180 Q260 -130 260 -60 L300 110 Q310 170 250 170 Q210 170 180 110 L150 60 H-150 L-180 110 Q-210 170 -250 170 Q-310 170 -300 110 Z" fill="url(#gA)" stroke="rgba(255,255,255,.4)" stroke-width="3"/>'
            f'<rect x="-200" y="-40" width="90" height="28" rx="6" fill="#fff"/><rect x="-169" y="-71" width="28" height="90" rx="6" fill="#fff"/>'
            f'<circle cx="150" cy="-60" r="18" fill="{L}"/><circle cx="190" cy="-24" r="18" fill="{O}"/><circle cx="110" cy="-24" r="18" fill="{K}"/><circle cx="150" cy="12" r="18" fill="#fff"/>')

def m_bag(r, a, b):
    return (f'<path d="M-90 -120 Q-90 -230 0 -230 Q90 -230 90 -120" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M-200 -130 H200 L230 220 Q232 240 212 240 H-212 Q-232 240 -230 220 Z" fill="url(#gA)"/>'
            f'<path d="M-200 -130 H200 L205 -80 H-205Z" fill="rgba(0,0,0,.18)"/>' + can(-40, 150, 1.5, L) + bottle(70, 150, 1.25, O))

def m_tag(r, a, b):
    return (f'<g transform="rotate(-18)"><path d="M-220 -110 H120 L230 0 L120 110 H-220 Q-240 110 -240 90 V-90 Q-240 -110 -220 -110Z" fill="{O}"/>'
            f'<circle cx="140" cy="0" r="22" fill="#170733"/>' + lines(-190, -50, 260, 4, 30, "rgba(23,7,51,.45)", r) + '</g>')

def m_coins(r, a, b):
    out = ""
    for s, (x, n) in enumerate([(-120, 5), (0, 8), (120, 3)]):
        for i in range(n):
            y = 120 - i * 26
            out += f'<ellipse cx="{x}" cy="{y+10}" rx="56" ry="18" fill="#b86f00"/><ellipse cx="{x}" cy="{y}" rx="56" ry="18" fill="{O}"/>'
    return out

def m_globe(r, a, b):
    return (f'<circle r="220" fill="url(#gA)" stroke="rgba(255,255,255,.5)" stroke-width="3"/>'
            + "".join(f'<ellipse rx="{rx}" ry="220" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3"/>' for rx in (70, 150))
            + "".join(f'<path d="M{-math.sqrt(220**2-y*y):.0f} {y} H{math.sqrt(220**2-y*y):.0f}" stroke="rgba(255,255,255,.35)" stroke-width="3"/>' for y in (-140, -70, 0, 70, 140))
            + f'<circle cx="-90" cy="-60" r="20" fill="{L}"/><circle cx="60" cy="40" r="20" fill="{O}"/><circle cx="120" cy="-110" r="20" fill="#fff"/>')

def m_magnifier(r, a, b):
    return (f'<rect x="80" y="80" width="60" height="180" rx="30" fill="{O}" transform="rotate(-45 110 170)"/>'
            f'<circle cx="-30" cy="-30" r="150" fill="rgba(255,255,255,.12)" stroke="#fff" stroke-width="22"/>'
            f'<path d="M-110 -60 Q-80 -110 -20 -120" fill="none" stroke="rgba(255,255,255,.7)" stroke-width="10" stroke-linecap="round"/>')

def m_viewfinder(r, a, b):
    out = m_tv(r, a, b)
    for sx, sy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        x, y = 150 * sx - 10, 70 * sy + 30
        out += f'<path d="M{x-40*sx} {y} H{x} V{y-40*sy}" fill="none" stroke="{L}" stroke-width="10" stroke-linecap="round" transform="translate({-sx*0} 0)"/>'
    return out

def m_phones3(r, a, b):
    out = ""
    for i, (dx, s) in enumerate([(-250, .78), (250, .78), (0, 1)]):
        out += f'<g transform="translate({dx} {(1-s)*120}) scale({s})">' + m_phone(r, [K, O, a][i], [L, P, b][i]) + "</g>"
    return out

def m_calendar(r, a, b):
    out = panel(-230, -210, 460, 420, 26, "#f7f1fb") + f'<path d="M-230 -184 Q-230 -210 -204 -210 H204 Q230 -210 230 -184 V-120 H-230Z" fill="{P}"/>'
    out += '<rect x="-150" y="-240" width="20" height="60" rx="10" fill="#e6dcf2"/><rect x="130" y="-240" width="20" height="60" rx="10" fill="#e6dcf2"/>'
    for i in range(20):
        x, y = -190 + (i % 5) * 80, -90 + (i // 5) * 70
        c = [K, L, O][i % 3] if i in (3, 8, 12, 17) else "#e3d6ee"
        out += f'<rect x="{x}" y="{y}" width="56" height="48" rx="10" fill="{c}"/>'
    return out

def m_network(r, a, b):
    pts = [(0, 0), (-240, -130), (230, -150), (-260, 140), (240, 150), (0, -220), (0, 220)]
    out = "".join(f'<path d="M0 0 L{x} {y}" stroke="rgba(255,255,255,.4)" stroke-width="5"/>' for x, y in pts[1:])
    out += '<path d="M-240 -130 L0 -220 L230 -150 M-260 140 L0 220 L240 150" stroke="rgba(255,255,255,.25)" stroke-width="4" fill="none"/>'
    out += "".join(f'<circle cx="{x}" cy="{y}" r="{70 if i==0 else 40}" fill="{ACC[i%4] if i else "#fff"}"/>' for i, (x, y) in enumerate(pts))
    return out + can(0, 40, 0.8, P)

def m_heart(r, a, b):
    return f'<path d="M0 90 C-160 -10 -150 -150 -60 -150 C-20 -150 0 -110 0 -110 C0 -110 20 -150 60 -150 C150 -150 160 -10 0 90Z" fill="{K}" stroke="rgba(255,255,255,.5)" stroke-width="3"/>'

def m_book(r, a, b):
    return (f'<path d="M0 -150 Q-150 -210 -300 -170 V170 Q-150 130 0 190Z" fill="#f7f1fb"/><path d="M0 -150 Q150 -210 300 -170 V170 Q150 130 0 190Z" fill="#ece1f5"/>'
            + lines(-260, -120, 200, 9, 28, "#cbb8dc", r) + lines(60, -120, 200, 9, 28, "#cbb8dc", r)
            + f'<rect x="-6" y="-150" width="12" height="340" fill="{P}"/>')

def m_sparkle(r, a, b):
    return f'<path d="M0 -60 Q8 -8 60 0 Q8 8 0 60 Q-8 8 -60 0 Q-8 -8 0 -60Z" fill="{L}"/>'

def m_play(r, a, b):
    return f'<circle r="70" fill="#fff"/><path d="M-22 -36 L40 0 L-22 36Z" fill="{K}"/>'

PLAN = {  # slug order (01..27): (main, secondary, small)
 1: ("phone", "billboard", "chart"), 2: ("tv", "shield", "play"), 3: ("chart", "coins", "phone"), 4: ("cards", "heart", "shield"),
 5: ("phone", "bag", "tag"), 6: ("viewfinder", "sparkle", "magnifier"), 7: ("funnel", "donut", "sparkle"), 8: ("doc", "shield", "sparkle"),
 9: ("steps", "phone", "sparkle"), 10: ("film", "clapper", "sparkle"), 11: ("clapper", "film", "play"), 12: ("tag", "coins", "sparkle"),
 13: ("cards", "magnifier", "sparkle"), 14: ("viewfinder", "magnifier", "sparkle"), 15: ("shield", "doc", "sparkle"), 16: ("phones3", "play", "sparkle"),
 17: ("tv", "play", "sparkle"), 18: ("controller", "tv", "sparkle"), 19: ("bag", "phone", "sparkle"), 20: ("donut", "chart", "coins"),
 21: ("doc", "tag", "sparkle"), 22: ("scales", "shield", "sparkle"), 23: ("globe", "doc", "scales"), 24: ("bag", "tv", "tag"),
 25: ("network", "funnel", "sparkle"), 26: ("calendar", "chart", "sparkle"), 27: ("book", "magnifier", "sparkle"),
 28: ("billboard", "chart", "globe"), 29: ("network", "billboard", "sparkle"), 30: ("billboard", "viewfinder", "magnifier"),
 31: ("globe", "billboard", "coins"), 32: ("billboard", "sparkle", "play"), 33: ("funnel", "phone", "chart"),
 34: ("scales", "billboard", "phone"), 35: ("controller", "billboard", "sparkle"), 36: ("calendar", "film", "coins"),
 37: ("cards", "billboard", "chart"), 38: ("tv", "scales", "chart"), 39: ("donut", "magnifier", "sparkle"),
 40: ("shield", "viewfinder", "play"), 41: ("phone", "play", "sparkle"), 42: ("heart", "billboard", "chart"),
 43: ("network", "heart", "sparkle"), 44: ("billboard", "phones3", "heart"), 45: ("viewfinder", "billboard", "sparkle"),
 46: ("phones3", "sparkle", "chart"), 47: ("phone", "steps", "play"), 48: ("clapper", "doc", "film"),
 49: ("film", "bag", "tag"), 50: ("clapper", "tv", "coins"), 51: ("globe", "tv", "film"), 52: ("film", "coins", "doc"),
}

def svg(idx, seed):
    r = random.Random(seed)
    c1, c2 = BGS[idx % 4]
    a, b = ACC[idx % 4], ACC[(idx + 2) % 4]
    blobs = "".join(f'<circle cx="{r.randint(0,1600)}" cy="{r.randint(0,900)}" r="{r.randint(220,380)}" fill="{ACC[(idx+i)%4]}" opacity="{r.uniform(.28,.5):.2f}"/>' for i in range(4))
    hz = 610
    grid = "".join(f'<path d="M{800 + (x-800)*0.25:.0f} {hz} L{x} 900" stroke="{L}" stroke-opacity=".16" stroke-width="2"/>' for x in range(-1600, 3300, 160))
    grid += "".join(f'<path d="M0 {hz + (900-hz)*t*t:.0f} H1600" stroke="{L}" stroke-opacity=".14" stroke-width="2"/>' for t in [i/7 for i in range(1, 8)])
    main, sec, small = PLAN[idx]
    flip = idx % 2 == 0
    mx, sx, smx = (1020, 390, 240) if not flip else (600, 1230, 1380)
    sc = 1.0 if main not in ("film", "timeline", "tv", "viewfinder", "phones3", "billboard", "steps") else 0.92
    body = (f'<g transform="translate({sx} 620) scale(0.7)" opacity=".95" filter="url(#sh)">{MOT[sec](r, b, a)}</g>'
            f'<g transform="translate({mx} 430) scale({sc*1.12:.2f})" filter="url(#sh)">{MOT[main](r, a, b)}</g>'
            f'<g transform="translate({smx} 190) scale(0.5)" filter="url(#sh)">{MOT[small](r, a, b)}</g>')
    prod = (can if idx % 3 else bottle)(sx + (150 if not flip else -150), 840, 1.25, a)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity=".05"/></linearGradient>
<linearGradient id="gA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{P if a != P else K}"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6c2bd9"/><stop offset="1" stop-color="#f05aa8"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#cfc6dc"/><stop offset=".45" stop-color="#ffffff"/><stop offset="1" stop-color="#a99cbd"/></linearGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="110"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="24" stdDeviation="22" flood-color="#05010d" flood-opacity=".55"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="{seed}"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .07 0"/></filter>
</defs>
<rect width="1600" height="900" fill="url(#bg)"/>
<g filter="url(#blur)">{blobs}</g>
{grid}
{body}
{prod}
<rect width="1600" height="900" filter="url(#grain)"/>
</svg>'''

MOT = {k[2:]: v for k, v in globals().items() if k.startswith("m_")}

def main():
    from playwright.sync_api import sync_playwright
    posts = sorted(SRC.glob("*.md"))
    only = set(sys.argv[1:])
    with sync_playwright() as p:
        import shutil, os
        exe = os.environ.get("CHROME_BIN") or shutil.which("google-chrome-stable") or shutil.which("google-chrome") or shutil.which("chromium")
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        for f in posts:
            idx = int(f.stem)
            slug = re.search(r"^slug:\s*(.+)$", f.read_text(), re.M).group(1).strip()
            if only and slug not in only and f.stem not in only:
                continue
            pg.set_content(f"<html><body style='margin:0'>{svg(idx, 1000 + idx * 7)}</body></html>")
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": 1600, "height": 900})
            im = Image.open(io.BytesIO(png)).convert("RGB")
            d = OUT / slug
            d.mkdir(parents=True, exist_ok=True)
            im.save(d / "hero-1600.webp", "WEBP", quality=80, method=6)
            im.resize((800, 450), Image.LANCZOS).save(d / "hero-800.webp", "WEBP", quality=80, method=6)
            og = im.crop((0, 30, 1600, 870)).resize((1200, 630), Image.LANCZOS)
            og.save(d / "og.jpg", "JPEG", quality=82, optimize=True, progressive=True)
            print(slug, (d / "hero-1600.webp").stat().st_size // 1024, "KB")
        b.close()

if __name__ == "__main__":
    main()
