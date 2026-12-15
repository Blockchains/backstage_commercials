import math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1920, 1080, 30
FONT = '/usr/share/fonts/truetype/sand-box/google/Fredoka/Fredoka-VariableFont_wdth,wght.ttf'
ASSETS = '/workspace/billboard-slots/assets'
_fc = {}
def font(size, weight=700):
    k = (size, weight)
    if k not in _fc:
        f = ImageFont.truetype(FONT, size); f.set_variation_by_axes([100, min(weight, 700)]); _fc[k] = f
    return _fc[k]
def ease(k): k = min(1, max(0, k)); return k*k*(3-2*k)
def eout(k): k = min(1, max(0, k)); return 1-(1-k)**3
def lerp(a, b, k): return a + (b-a)*k

def grad(size, c1=(142,47,227), c2=(196,43,208), c3=(240,43,158)):
    w, h = size
    x = np.linspace(0, 1, w)[None, :]; y = np.linspace(0, 1, h)[:, None]
    t = (x + y) / 2
    a = np.array(c1); b = np.array(c2); c = np.array(c3)
    out = np.where(t[..., None] < .5, a + (b-a)*(t[..., None]*2), b + (c-b)*((t[..., None]-.5)*2))
    return Image.fromarray(out.astype(np.uint8), 'RGB')

BG = None
def sparkle(d, cx, cy, r, col):
    pts = []
    for i in range(8):
        ang = math.pi/2 * i / 2 - math.pi/2
        rr = r if i % 2 == 0 else r*0.32
        pts.append((cx + rr*math.cos(ang), cy + rr*math.sin(ang)))
    d.polygon(pts, fill=col)

SPARKS_ALL = [(120, 140, 34, (184, 221, 58, 255)), (1780, 160, 26, (240, 43, 158, 255)), (1840, 880, 40, (142, 47, 227, 230)),
          (90, 930, 28, (255, 166, 43, 255)), (520, 1000, 18, (240, 43, 158, 220)), (1420, 70, 16, (184, 221, 58, 255)),
          (1640, 520, 14, (255, 166, 43, 230)), (330, 560, 14, (142, 47, 227, 200)), (1150, 1010, 22, (184, 221, 58, 240))]
SPARKS = [SPARKS_ALL[0], SPARKS_ALL[2], SPARKS_ALL[3]]

def background():
    global BG
    if BG is None:
        img = Image.new('RGB', (W, H), (253, 250, 253))
        for (cx, cy, r, col, al) in [(300, 200, 720, (182, 120, 245), 50), (1650, 900, 760, (247, 120, 200), 42), (1500, 100, 520, (201, 242, 58), 36), (400, 950, 500, (255, 190, 90), 22)]:
            m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
            d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=al); m = m.filter(ImageFilter.GaussianBlur(220))
            img = Image.composite(Image.new('RGB', (W, H), col), img, m)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for (x, y, r, c) in SPARKS: sparkle(d, x, y, r, c)
        img = img.convert('RGBA'); img.alpha_composite(ov); img = img.convert('RGB')
        BG = img
    return BG.copy()

WORDMARK = Image.open(f'{ASSETS}/wordmark.png').convert('RGBA')
ICON = Image.open(f'{ASSETS}/icon.png').convert('RGBA')
def fit_w(im, w):
    return im.resize((int(w), int(round(im.height * w / im.width))), Image.LANCZOS)
def paste_c(img, im, cx, cy, alpha=1.0):
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v*alpha)))
    img.paste(im, (int(cx - im.width/2), int(cy - im.height/2)), im)

def logo(size):
    return fit_w(ICON, size)

def wordmark(draw_img, x, y, size, anchor_center=False):
    im = fit_w(WORDMARK, size)
    if not anchor_center: x = x + im.width/2
    paste_c(draw_img, im, x, y)
    return im.width

def grad_text(img, xy, text, f, anchor='mm'):
    mask = Image.new('L', img.size, 0); ImageDraw.Draw(mask).text(xy, text, font=f, fill=255, anchor=anchor)
    img.paste(grad(img.size), (0, 0), mask)

def ui(t):
    i = int(round(t * 25)) + 1
    i = min(max(i, 1), len(__import__('os').listdir('fr_ui')))
    return Image.open(f'fr_ui/{i:05d}.png').convert('RGB')

def footage(kind, t):
    i = int(t * 30) % 300 + 1
    return Image.open(f'fr_{kind}/{i:05d}.png').convert('RGB')

def view(frame, cx, cy, z):
    """crop around (cx,cy) in 3840x2160 coords with zoom z (1 = full)"""
    cw, ch = 3840 / z, 2160 / z
    cx = min(max(cx, cw/2), 3840 - cw/2); cy = min(max(cy, ch/2), 2160 - ch/2)
    return frame.crop((int(cx-cw/2), int(cy-ch/2), int(cx+cw/2), int(cy+ch/2))).resize((W, H), Image.LANCZOS)

def rounded_shadow(base, img, xy, radius=28, shadow=40, alpha=70):
    w, h = img.size
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), radius=radius, fill=255)
    sh = Image.new('L', base.size, 0); ImageDraw.Draw(sh).rounded_rectangle((xy[0], xy[1]+18, xy[0]+w, xy[1]+h+18), radius=radius, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(shadow))
    base.paste(Image.new('RGB', base.size, (30, 27, 75)), (0, 0), sh)
    base.paste(img, xy, m)

def caption(img, t, t0, step, text, dur, pos='bottom', side='left'):
    """kinetic lower-third caption; t relative to scene start"""
    k_in = eout((t - t0) / .45); k_out = ease((t - (t0 + dur - .35)) / .35)
    if k_in <= 0 or k_out >= 1: return
    a = k_in * (1 - k_out)
    f1 = font(26, 700); f2 = font(46, 700)
    d0 = ImageDraw.Draw(img)
    tw = max(d0.textlength(text, font=f2), d0.textlength(step, font=f1))
    pw, ph = int(tw + 150), 128
    pill = Image.new('RGBA', (pw, ph), (255, 255, 255, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((0, 0, pw-1, ph-1), radius=24, fill=(255, 255, 255, 246), outline=(232, 220, 238, 255), width=2)
    # number badge
    badge = grad((76, 76)).convert('RGBA'); bm = Image.new('L', (76, 76), 0); ImageDraw.Draw(bm).ellipse((0, 0, 75, 75), fill=255)
    pill.paste(badge, (26, 26), bm)
    pd.text((64, 64), step.split()[0] if step[0].isdigit() else '•', font=font(38, 700), fill='white', anchor='mm')
    lab = step.split(' ', 1)[1] if step[0].isdigit() else step
    pd.text((124, 42), lab.upper(), font=f1, fill=(142, 47, 227), anchor='lm')
    pd.text((124, 88), text, font=f2, fill=(38, 20, 61), anchor='lm')
    x = (90 + int((1 - k_in) * -60)) if side == 'left' else (W - pw - 90 - int((1 - k_in) * -60)); y = (H - ph - 70 + int(k_out * 30)) if pos == 'bottom' else (56 - int(k_out * 30))
    sh = Image.new('L', img.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x, y+14, x+pw, y+ph+14), radius=44, fill=int(70*a))
    sh = sh.filter(ImageFilter.GaussianBlur(24)); img.paste(Image.new('RGB', img.size, (120, 30, 110)), (0, 0), sh)
    if a < 1:
        al = pill.getchannel('A').point(lambda v: int(v * a)); pill.putalpha(al)
    img.paste(pill, (x, y), pill)

def tag(img, text, x, y, kind='dark', size=34):
    f = font(size, 700); d = ImageDraw.Draw(img, 'RGBA')
    tw = d.textlength(text, font=f); pw, ph = int(tw + 48), int(size*1.9)
    if kind == 'grad':
        g = grad((pw, ph)).convert('RGBA'); m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw-1, ph-1), radius=ph//2, fill=255)
        img.paste(g, (x, y), m); d.text((x+pw/2, y+ph/2), text, font=f, fill='white', anchor='mm')
    else:
        d.rounded_rectangle((x, y, x+pw, y+ph), radius=ph//2, fill=(15, 23, 42, 190))
        d.text((x+pw/2, y+ph/2), text, font=f, fill='white', anchor='mm')
    return pw

# ---------------- scenes ----------------
def sc_title(t, dur):
    img = background()
    k = eout(t / .8)
    wm = fit_w(WORDMARK, int(1180 * lerp(.72, 1, k)))
    paste_c(img, wm, W//2, 440 + int((1-k)*30), k)
    d = ImageDraw.Draw(img, 'RGBA')
    k3 = eout((t - .7) / .7)
    if k3 > 0:
        d.text((W//2, 680 + int((1-k3)*30)), 'Place products into film scenes, naturally.', font=font(60, 600), fill=(38, 20, 61, int(255*k3)), anchor='mm')
    k4 = eout((t - 1.1) / .6)
    if k4 > 0:
        wpx = int(380 * k4)
        g = grad((max(wpx, 1), 12)).convert('RGBA'); m = Image.new('L', (max(wpx, 1), 12), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, wpx-1, 11), radius=6, fill=int(255*k4))
        img.paste(g, (W//2 - wpx//2, 745), m)
    k5 = eout((t - 1.4) / .6)
    if k5 > 0:
        txt = 'AI product placement for film and TV'
        f = font(34, 600); tw = int(d.textlength(txt, font=f)); pw, ph = tw + 64, 68
        x, y = W//2 - pw//2, 800
        d.rounded_rectangle((x, y, x+pw, y+ph), radius=ph//2, fill=(255, 255, 255, int(235*k5)), outline=(241, 214, 243, int(255*k5)), width=3)
        d.text((W//2, y + ph//2), txt, font=f, fill=(109, 31, 192, int(255*k5)), anchor='mm')
    return img

def sc_hero(t, dur):
    src_t = 2.6 + t * 0.9
    z = lerp(1.0, 1.12, ease(t / dur))
    fr = view(ui(src_t), 1920 - t*20, 1080 - t*15, z)
    return fr

def sc_upload(t, dur):
    # source 13.4 .. 21.3 mapped
    src_t = lerp(13.6, 22.3, t / dur)
    k = ease(t / dur)
    z = lerp(1.25, 1.42, k)
    fr = view(ui(src_t), 1920, lerp(1180, 1300, k), z)
    caption(fr, t, .3, '1 Upload', 'Upload your clip and product', dur)
    return fr

def sc_proc(t, dur):
    src_t = lerp(23.1, 46.9, t / dur)
    k = ease(t / dur)
    z = lerp(1.35, 1.7, k)
    fr = view(ui(src_t), 1920, 1000, z)
    if t < dur * .55:
        caption(fr, t, .2, '2 Pick the scene', 'Finds the most stable shot', dur * .55)
    else:
        caption(fr, t, dur * .55 + .05, '3 AI placement', 'Places the product on the shelf', dur * .45)
    return fr

def sc_result(t, dur):
    src_t = 47.3 + t
    k = ease(t / dur)
    z = lerp(1.0, 1.1, ease(t / (dur * .8)))
    fr = view(ui(src_t), 1920, lerp(1110, 1130, k), z)
    caption(fr, t, .3, '4 Render and shop', 'A pop-up links viewers to the product', dur, side='right')
    return fr

def sc_ba(t, dur):
    img = background()
    fw, fh = 1536, 864
    x0, y0 = (W - fw)//2, 70
    before = footage('before', t + .3).resize((fw, fh), Image.LANCZOS)
    after = footage('after', t + .3).resize((fw, fh), Image.LANCZOS)
    # wipe position
    if t < 1.2: p = 0
    elif t < 3.4: p = ease((t - 1.2) / 2.2)
    else: p = 1
    comp = before.copy()
    wx = int(fw * p)
    if wx > 0: comp.paste(after.crop((0, 0, wx, fh)), (0, 0))
    rounded_shadow(img, comp, (x0, y0), radius=30)
    d = ImageDraw.Draw(img, 'RGBA')
    if 0 < wx < fw:
        lx = x0 + wx
        d.line((lx, y0, lx, y0 + fh), fill=(255, 255, 255, 255), width=6)
        d.ellipse((lx-34, y0+fh//2-34, lx+34, y0+fh//2+34), fill=(255, 255, 255, 255))
        d.line((lx-12, y0+fh//2, lx-4, y0+fh//2-10), fill=(79, 70, 229), width=5); d.line((lx-12, y0+fh//2, lx-4, y0+fh//2+10), fill=(79, 70, 229), width=5)
        d.line((lx+12, y0+fh//2, lx+4, y0+fh//2-10), fill=(79, 70, 229), width=5); d.line((lx+12, y0+fh//2, lx+4, y0+fh//2+10), fill=(79, 70, 229), width=5)
    if p < .98: tag(img, 'Before', x0 + 28, y0 + 28)
    if p > .02: 
        f = font(34, 700); tw = int(ImageDraw.Draw(img).textlength('After · Billboard Slots', font=f) + 48)
        tag(img, 'After · Billboard Slots', x0 + fw - 28 - tw, y0 + 28, 'grad')
    # bottom caption
    k = eout((t - .3) / .5)
    if k > 0:
        d.text((W//2, 1000), 'Real footage in, product placed naturally, rendered in the browser', font=font(40, 600), fill=(51, 65, 85, int(255*k)), anchor='mm')
    return img

def sc_end(t, dur):
    img = background()
    d = ImageDraw.Draw(img, 'RGBA')
    k = eout(t / .7)
    wm = fit_w(WORDMARK, int(1120 * lerp(.8, 1, k)))
    paste_c(img, wm, W//2, 330, k)
    k2 = eout((t - .3) / .6)
    if k2 > 0:
        d.text((W//2, 560 + int((1-k2)*20)), 'Place products into film scenes, naturally.', font=font(54, 600), fill=(38, 20, 61, int(255*k2)), anchor='mm')
    k3 = eout((t - .6) / .6)
    if k3 > 0:
        f = font(50, 600); txt = 'https://billboardslots.com'
        tw = int(d.textlength(txt, font=f)); pw, ph = tw + 120, 112
        x, y = W//2 - pw//2, 650
        g = grad((pw, ph)).convert('RGBA'); m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw-1, ph-1), radius=ph//2, fill=int(255*k3))
        img.paste(g, (x, y), m)
        d.text((W//2, y + ph//2), txt, font=f, fill=(255, 255, 255, int(255*k3)), anchor='mm')
    k4 = eout((t - 1.0) / .6)
    if k4 > 0:
        steps = ['Upload', 'Pick the scene', 'AI placement', 'Render and shop']
        f = font(34, 600)
        widths = [d.textlength(s, font=f) + 76 for s in steps]
        total = sum(widths) + 40 * (len(steps) - 1)
        x = W//2 - total/2
        for i, s in enumerate(steps):
            col = (142, 47, 227) if i % 2 == 0 else (240, 43, 158)
            d.ellipse((x, 840, x+50, 890), fill=col + (int(255*k4),))
            d.text((x+25, 865), str(i+1), font=font(28, 700), fill=(255, 255, 255, int(255*k4)), anchor='mm')
            d.text((x+64, 865), s, font=f, fill=(60, 40, 85, int(255*k4)), anchor='lm')
            x += widths[i] + 40
    return img

SCENES = [('title', sc_title, 3.6), ('hero', sc_hero, 4.0), ('upload', sc_upload, 6.2), ('proc', sc_proc, 5.4),
          ('result', sc_result, 6.6), ('ba', sc_ba, 6.4), ('end', sc_end, 4.8)]
XF = 0.5

def main(out):
    total = sum(s[2] for s in SCENES) - XF * (len(SCENES) - 1)
    n = int(round(total * FPS))
    starts = []; acc = 0
    for s in SCENES:
        starts.append(acc); acc += s[2] - XF
    print('total', total, n, starts, flush=True)
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        cur = None
        for j, (name, fn, dur) in enumerate(SCENES):
            st = starts[j]
            if st <= t < st + dur or j == len(SCENES) - 1:
                fr = fn(t - st, dur)
                if cur is None:
                    cur = fr
                else:
                    k = (t - st) / XF
                    bg = background()
                    if k < .5:
                        cur = Image.blend(cur, bg, ease(k * 2))
                    else:
                        cur = Image.blend(bg, fr, ease((k - .5) * 2))
                # if next scene starts within this frame? handled by loop order: previous computed first
        proc.stdin.write(cur.tobytes())
        if i % 60 == 0: print(i, flush=True)
    proc.stdin.close(); proc.wait()

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        for spec in sys.argv[2:]:
            name, t = spec.split(':'); t = float(t)
            fn = dict((s[0], s) for s in SCENES)[name]
            fn[1](t, fn[2]).save(f'still_{name}_{t}.png')
    else:
        main(sys.argv[1] if len(sys.argv) > 1 else 'promo_master.mp4')
