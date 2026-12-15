import sys; sys.argv=['x','none']
exec(open('render.py').read().split("if __name__")[0])
img = background()
d = ImageDraw.Draw(img, 'RGBA')
wm = fit_w(WORDMARK, 760); img.paste(wm, (100, 120), wm)
d.text((110, 380), 'Place products into', font=font(64, 600), fill=(38, 20, 61), anchor='lm')
grad_text(img, (110, 475), 'film scenes, naturally.', font(64, 600), anchor='lm')
d.text((110, 560), 'Upload a clip and a product.', font=font(34, 500), fill=(91, 74, 112), anchor='lm')
steps=['Upload','Pick the scene','AI placement','Render and shop']
f = font(30, 600)
x=110; yy=630
for i,s in enumerate(steps):
    col = (142, 47, 227) if i % 2 == 0 else (240, 43, 158)
    d.ellipse((x, yy, x+44, yy+44), fill=col)
    d.text((x+22, yy+22), str(i+1), font=font(24, 700), fill='white', anchor='mm')
    d.text((x+56, yy+22), s, font=f, fill=(60, 40, 85), anchor='lm')
    x += 56 + d.textlength(s, font=f) + 34
    if i == 1:
        x = 110; yy = 696
txt='https://billboardslots.com'; fp = font(34, 600); tw=int(d.textlength(txt, font=fp)); pw, ph = tw+72, 72
g = grad((pw, ph)).convert('RGBA'); m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw-1, ph-1), radius=ph//2, fill=255)
img.paste(g, (110, 800), m); d.text((110+pw/2, 800+ph/2), txt, font=fp, fill='white', anchor='mm')
fw, fh = 780, 439
fr = footage('after', 2.0).resize((fw, fh), Image.LANCZOS)
rounded_shadow(img, fr, (1060, 320), radius=28)
lbl = 'After · Billboard Slots'; f = font(28, 600); tw = int(ImageDraw.Draw(img).textlength(lbl, font=f) + 48)
tag(img, lbl, 1060+fw-28-tw, 344, 'grad', 28)
img.save('poster_1920.png')
img.resize((1280, 720), Image.LANCZOS).save('poster_1280.png')
