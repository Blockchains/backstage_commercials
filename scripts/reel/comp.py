import cv2, numpy as np, subprocess, sys, json
# id: (edited key, start, vf, product ROI x0,y0,x1,y1, tracking exclude rects)
C = {
 '7187392': ('k2_nike', 0.5, 'scale=1920:1080', (0,700,700,1080), [(0,0,1920,560),(560,0,1920,1080)]),
 '8051336': ('k3_sbux', 1, 'crop=2160:1215:0:1700,scale=1920:1080', (760,300,1400,980), [(0,0,1350,1080)]),
 '9070184': ('k5_redbull', 0.5, 'scale=1920:1080', (1200,700,1800,1080), [(0,0,1920,820),(0,0,1050,1080)]),
 '7514348': ('k4_huawei', 1, 'scale=1920:1080', (850,600,1750,1080), [(350,0,1500,1080)]),
}
i = sys.argv[1]; n, ss, vf, roi, excl = C[i]; DUR=float(sys.argv[2]); STATIC=len(sys.argv)>3
W, H = 1920, 1080; N = int(round(DUR*30))
o = cv2.imread(f'key/{i}.png'); e = cv2.resize(cv2.imread(f'key/{n}.png'), (W, H), interpolation=cv2.INTER_LANCZOS4)
bl = cv2.GaussianBlur(e, (0,0), 1.2); e = cv2.addWeighted(e, 1.6, bl, -0.6, 0)  # unsharp
d = cv2.GaussianBlur(cv2.absdiff(o, e).max(axis=2), (0,0), 3)
m = (d > 26).astype(np.uint8)
r = np.zeros_like(m); x0,y0,x1,y1 = roi; r[y0:y1, x0:x1] = 1; m &= r
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
# drop tiny blobs, fill holes
k, lab, st, _ = cv2.connectedComponentsWithStats(m)
keep = np.zeros_like(m)
for j in range(1, k):
    if st[j, cv2.CC_STAT_AREA] > 1500: keep[lab == j] = 1
if i == '7187392':
    d2 = cv2.GaussianBlur(cv2.absdiff(o, e).max(axis=2), (0,0), 2); m2 = ((d2 > 12).astype(np.uint8) & r)
    m2 = cv2.morphologyEx(m2, cv2.MORPH_OPEN, np.ones((5,5),np.uint8))
    k2, lab2, st2, _ = cv2.connectedComponentsWithStats(m2); pts_ = []
    for j in range(1, k2):
        if st2[j, cv2.CC_STAT_AREA] > 800: pts_.append(np.column_stack(np.nonzero(lab2 == j))[:, ::-1])
    hull = cv2.convexHull(np.vstack(pts_).astype(np.int32)); keep = np.zeros_like(m); cv2.fillConvexPoly(keep, hull, 1)
ff = keep.copy()*255; h2 = np.zeros((H+2, W+2), np.uint8); cv2.floodFill(ff, h2, (0,0), 128)
keep = ((ff != 128)).astype(np.uint8)
keep = cv2.dilate(keep, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
alpha = cv2.GaussianBlur(keep.astype(np.float32), (0,0), 5)
cv2.imwrite(f'out/mask_{i}.png', (alpha*255).astype(np.uint8))
raw = subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f'src/{i}.mp4','-t',str(DUR+0.2),'-an','-vf',vf+',fps=30','-f','rawvideo','-pix_fmt','bgr24','-'], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)[:N]
bgm = np.full((H, W), 255, np.uint8)
for (a,b,c,dd) in excl: bgm[b:dd, a:c] = 0
bgm[keep > 0] = 0
def gray(f): return cv2.cvtColor(cv2.resize(f, (960,540)), cv2.COLOR_BGR2GRAY)
small_m = cv2.resize(bgm, (960,540))
T = np.eye(3); prev = gray(fr[0]); pts = cv2.goodFeaturesToTrack(prev, 400, 0.003, 6, mask=small_m)
enc = subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','medium','-pix_fmt','yuv420p',f'out/c_{i}.mp4'], stdin=subprocess.PIPE)
log = []
for t, f in enumerate(fr):
    if t > 0:
        cur = gray(f)
        if pts is not None and len(pts) >= 12:
            nxt, stt, _ = cv2.calcOpticalFlowPyrLK(prev, cur, pts, None, winSize=(31,31), maxLevel=4)
            g = stt.ravel() == 1
            A, inl = cv2.estimateAffinePartial2D(pts[g], nxt[g], method=cv2.RANSAC, ransacReprojThreshold=1.0)
            if A is not None and not STATIC:
                A[:, 2] *= 2
                T = np.vstack([A, [0,0,1]]) @ T
        prev = cur; pts = cv2.goodFeaturesToTrack(cur, 400, 0.003, 6, mask=cv2.warpPerspective(small_m, np.diag([.5,.5,1]) @ T @ np.diag([2,2,1]), (960,540)))
    p = cv2.warpPerspective(e, T, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = cv2.warpPerspective(alpha, T, (W, H))[..., None]
    out = (p * a + f * (1 - a)).astype(np.uint8)
    enc.stdin.write(out.tobytes()); log.append([round(T[0,2],2), round(T[1,2],2)])
enc.stdin.close(); enc.wait()
print(i, 'npts', 0 if pts is None else len(pts), 'frames', len(fr), 'shift samples', log[::30], log[-1])
