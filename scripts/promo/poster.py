import sys; sys.argv=['x','none']
exec(open('render.py').read().split("if __name__")[0])
img = background()
d = ImageDraw.Draw(img, 'RGBA')
lg = logo(64); img.paste(lg, (110, 150), lg)
wordmark(img, 190, 182, 56)
d.text((110, 330), 'Place products into', font=font(78, 800), fill=(15, 23, 42), anchor='lm')
grad_text(img, (110, 425), 'film scenes, naturally.', font(78, 800), anchor='lm')
d.text((110, 520), 'Upload a clip and a product. Get a shoppable scene.', font=font(32, 500), fill=(71, 85, 105), anchor='lm')
f = font(30, 700); txt='Try it free'; 
steps=['Upload','Pick the scene','AI placement','Render and shop']
x=110; yy=612
for i,s in enumerate(steps):
    d.ellipse((x, yy, x+40, yy+40), fill=(99,102,241))
    d.text((x+20, yy+20), str(i+1), font=font(22, 800), fill='white', anchor='mm')
    d.text((x+50, yy+20), s, font=font(28, 600), fill=(51,65,85), anchor='lm')
    x += 50 + d.textlength(s, font=font(28,600)) + 36
    if i == 1:
        x = 110; yy = 672
d.text((110, 800), 'blockchains.github.io/backstage_commercials', font=font(30, 600), fill=(99,102,241), anchor='lm')
fw, fh = 860, 484
fr = footage('after', 2.0).resize((fw, fh), Image.LANCZOS)
rounded_shadow(img, fr, (990, 300), radius=28)
tag(img, 'After · FBA.ai', 990+fw-28-176, 324, 'grad', 28)
img.save('poster_1920.png')
img.resize((1280, 720), Image.LANCZOS).save('poster_1280.png')
