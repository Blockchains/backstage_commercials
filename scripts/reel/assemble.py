import subprocess, numpy as np, cv2, os
from PIL import Image, ImageDraw, ImageFont
os.chdir('/workspace/billboard-slots/reel'); os.makedirs('build_tmp', exist_ok=True)
W, H, FPS, XF = 1920, 1080, 30, 0.6
FONT = '/usr/share/fonts/truetype/sand-box/google/Fredoka/Fredoka-VariableFont_wdth,wght.ttf'
def font(size, weight=700):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_axes([100, min(weight, 700)]); return f
def grad(size, c1=(142,47,227), c2=(196,43,208), c3=(240,43,158)):
    w, h = size; x = np.linspace(0,1,w)[None,:]; y = np.linspace(0,1,h)[:,None]; t = ((x+y)/2)[...,None]
    a, b, c = map(np.array, (c1, c2, c3))
    return Image.fromarray(np.where(t<.5, a+(b-a)*(t*2), b+(c-b)*((t-.5)*2)).astype(np.uint8), 'RGB')
def overlay(label, path):
    img = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(img, 'RGBA')
    f = font(34); text = 'Billboard Slots'; tw = d.textlength(text, font=f); pw, ph = int(tw+48), 64; x, y = 44, 40
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x, y+4, x+pw, y+ph+4), radius=ph//2, fill=90)
    img.paste((0,0,0,255), (0,0), sh.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(8)).point(lambda v: v))
    g = grad((pw, ph)).convert('RGBA'); m = Image.new('L', (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,ph-1), radius=ph//2, fill=255)
    img.paste(g, (x, y), m); d.text((x+pw/2, y+ph/2), text, font=f, fill='white', anchor='mm')
    f2 = font(28, 600); t2 = 'Placed: ' + label; tw2 = d.textlength(t2, font=f2); pw2, ph2 = int(tw2+44), 54
    x2 = W - 44 - pw2; d.rounded_rectangle((x2, y+5, x2+pw2, y+5+ph2), radius=ph2//2, fill=(15,23,42,185))
    d.text((x2+pw2/2, y+5+ph2/2), t2, font=f2, fill='white', anchor='mm')
    img.save(path)
CL = [  # name, source, start, dur, vf, label
 ('coke', 'out/v1_coke_i2v.mp4', 0, 7.0, 'crop=1920:1080:0:4', 'Coca-Cola'),
 ('nike', 'out/c_7187392.mp4', 0, 3.9, 'null', 'Nike'),
 ('sbux', 'out/c_8051336.mp4', 0, 8.4, 'null', 'Starbucks'),
 ('huawei', 'STILL', 0, 5.0, 'null', 'Huawei Watch'),
 ('redbull', 'out/c_9070184.mp4', 0, 3.95, 'null', 'Red Bull'),
]
enc = ['-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p','-r',str(FPS)]
for name, src, ss, dur, vf, label in CL:
    overlay(label, f'build_tmp/ov_{name}.png')
    if src == 'STILL':
        im = cv2.resize(cv2.imread('key/k4_huawei.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)
        bl = cv2.GaussianBlur(im, (0,0), 1.2); im = cv2.addWeighted(im, 1.5, bl, -0.5, 0)
        n = int(round(dur*FPS)); cx, cy = 1090, 760   # push in toward the box and watch
        p = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']+enc+['build_tmp/raw_huawei.mp4'], stdin=subprocess.PIPE)
        for k in range(n):
            u = k/(n-1); s = 1.0 + 0.08*(u*u*(3-2*u))
            M = np.array([[s,0,cx-s*cx],[0,s,cy-s*cy]], np.float32)
            p.stdin.write(cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).tobytes())
        p.stdin.close(); p.wait(); src = 'build_tmp/raw_huawei.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-i',f'build_tmp/ov_{name}.png','-t',str(dur),'-an','-filter_complex',
        f'[0:v]{vf},scale={W}:{H},fps={FPS},setsar=1[b];[b][1:v]overlay=0:0,format=yuv420p']+enc+[f'build_tmp/n_{name}.mp4'], check=True)
# head of first clip for the loop seam
subprocess.run(['ffmpeg','-v','error','-y','-i','build_tmp/n_coke.mp4','-t',str(XF),'-an']+enc+['build_tmp/n_head.mp4'], check=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(XF),'-i','build_tmp/n_coke.mp4','-an']+enc+['build_tmp/n_coke_tail.mp4'], check=True)
seq = ['n_coke_tail'] + ['n_'+c[0] for c in CL[1:]] + ['n_head']
durs = [float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'build_tmp/{s}.mp4'],capture_output=True,text=True).stdout) for s in seq]
inp = sum([['-i', f'build_tmp/{s}.mp4'] for s in seq], [])
fc = []; prev = '0:v'; off = 0
for k in range(1, len(seq)):
    off += durs[k-1] - XF if k == 1 else durs[k-1] - XF
    if k == 1: off = durs[0] - XF
    out = f'x{k}'; fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={XF}:offset={off:.4f}[{out}]'); prev = out
fc_s = ';'.join(fc)
# offsets must be cumulative
fc = []; prev = '0:v'; acc = durs[0]
for k in range(1, len(seq)):
    off = acc - XF; out = f'x{k}'; fc.append(f'[{prev}][{k}:v]xfade=transition=fade:duration={XF}:offset={off:.4f}[{out}]'); prev = out; acc = off + durs[k]
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',f'[{prev}]','-an','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-r',str(FPS),'-movflags','+faststart','billboard-slots-reel-1080p.mp4'], check=True)
print('durs', [round(d,3) for d in durs], 'total', round(acc,3))
