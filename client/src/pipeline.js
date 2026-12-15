// In-browser product placement pipeline for the static GitHub Pages site.
// No server is needed: frames are analysed on a canvas, placement uses the visitor's own
// xAI key when one is saved (otherwise a heuristic), and the output video is recorded
// from a canvas with MediaRecorder.

export const BASE = import.meta.env.BASE_URL || "/";
const XAI = "https://api.x.ai/v1";
export const KEY_STORAGE = "billboard_slots_xai_key";

export function getStoredKey() {
  try { return localStorage.getItem(KEY_STORAGE) || ""; } catch { return ""; }
}
export function storeKey(k) {
  try { if (k) localStorage.setItem(KEY_STORAGE, k); else localStorage.removeItem(KEY_STORAGE); } catch { /* ignore */ }
}

export function shoppingSearchUrl(query) {
  return "https://www.google.com/search?tbm=shop&q=" + encodeURIComponent((query || "").trim());
}

export function safeHttpUrl(url) {
  try {
    const u = new URL(url);
    return u.protocol === "https:" || u.protocol === "http:" ? u.href : "";
  } catch { return ""; }
}

// ---------------------------------------------------------------- media helpers
export function loadVideo(src) {
  return new Promise((resolve, reject) => {
    const v = document.createElement("video");
    v.muted = true;
    v.playsInline = true;
    v.preload = "auto";
    v.crossOrigin = "anonymous";
    v.onloadedmetadata = () => resolve(v);
    v.onerror = () => reject(new Error("Could not read the video file"));
    v.src = src;
  });
}

export function loadImage(src) {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.crossOrigin = "anonymous";
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error("Could not read the image file"));
    img.src = src;
  });
}

function seek(video, t) {
  return new Promise((resolve) => {
    if (Math.abs(video.currentTime - t) < 1e-3 && video.readyState >= 2) { resolve(); return; }
    const done = () => { video.removeEventListener("seeked", done); resolve(); };
    video.addEventListener("seeked", done);
    video.currentTime = t;
  });
}

function makeCanvas(w, h) {
  const c = document.createElement("canvas");
  c.width = w; c.height = h;
  return c;
}

// Estimate fps by playing a short portion and counting presented frames.
async function estimateFps(video) {
  if (typeof video.requestVideoFrameCallback !== "function") return 30;
  const frames = [];
  await seek(video, 0);
  await new Promise((resolve) => {
    let n = 0;
    const cb = (now, meta) => {
      frames.push(meta.mediaTime);
      n++;
      if (n >= 12 || video.ended) { video.pause(); resolve(); return; }
      video.requestVideoFrameCallback(cb);
    };
    video.requestVideoFrameCallback(cb);
    video.play().catch(() => resolve());
    setTimeout(() => { video.pause(); resolve(); }, 3000);
  });
  const deltas = [];
  for (let i = 1; i < frames.length; i++) {
    const d = frames[i] - frames[i - 1];
    if (d > 1e-3) deltas.push(d);
  }
  if (!deltas.length) return 30;
  deltas.sort((a, b) => a - b);
  const fps = 1 / deltas[Math.floor(deltas.length / 2)];
  return Math.max(1, Math.min(120, Math.round(fps * 100) / 100));
}

// ---------------------------------------------------------------- shot selection
const AW = 160;

function gray(data) {
  const g = new Float32Array(data.length / 4);
  for (let i = 0, j = 0; i < data.length; i += 4, j++) g[j] = 0.299 * data[i] + 0.587 * data[i + 1] + 0.114 * data[i + 2];
  return g;
}

function histDiff(a, b) {
  // 4x4x4 colour histogram correlation -> difference in [0, 1]
  const ha = new Float32Array(64), hb = new Float32Array(64);
  for (let i = 0; i < a.length; i += 4) {
    ha[(a[i] >> 6) * 16 + (a[i + 1] >> 6) * 4 + (a[i + 2] >> 6)]++;
    hb[(b[i] >> 6) * 16 + (b[i + 1] >> 6) * 4 + (b[i + 2] >> 6)]++;
  }
  let ma = 0, mb = 0;
  for (let i = 0; i < 64; i++) { ma += ha[i]; mb += hb[i]; }
  ma /= 64; mb /= 64;
  let num = 0, da = 0, db = 0;
  for (let i = 0; i < 64; i++) { num += (ha[i] - ma) * (hb[i] - mb); da += (ha[i] - ma) ** 2; db += (hb[i] - mb) ** 2; }
  let sim = da && db ? num / Math.sqrt(da * db) : 1;
  sim = Math.max(-1, Math.min(1, sim));
  return 1 - (sim + 1) / 2;
}

function meanAbsDiff(g1, g2) {
  let s = 0;
  for (let i = 0; i < g1.length; i++) s += Math.abs(g1[i] - g2[i]);
  return s / g1.length;
}

export async function selectShot(video, onProgress = () => {}) {
  const duration = video.duration;
  if (!isFinite(duration) || duration <= 0) throw new Error("Could not read the video duration");
  const fps = await estimateFps(video);
  const totalFrames = Math.max(1, Math.round(duration * fps));
  const AH = Math.max(2, Math.round(AW * video.videoHeight / video.videoWidth));
  const c = makeCanvas(AW, AH);
  const ctx = c.getContext("2d", { willReadFrequently: true });
  const samples = [];
  const step = 1 / fps;
  for (let i = 0; i < totalFrames; i++) {
    const t = Math.min(duration - 0.001, i * step + step / 2);
    await seek(video, Math.max(0, t));
    ctx.drawImage(video, 0, 0, AW, AH);
    samples.push(ctx.getImageData(0, 0, AW, AH).data);
    if (i % 10 === 0) onProgress(i / totalFrames);
    if (samples.length >= 1800) break;
  }
  const n = samples.length;
  const grays = samples.map(gray);

  // cut detection: histogram diff + gray diff, adaptive threshold
  const diffs = [];
  for (let i = 1; i < n; i++) {
    const hd = histDiff(samples[i - 1], samples[i]);
    const gd = Math.min(meanAbsDiff(grays[i - 1], grays[i]) / 60, 1);
    diffs.push(0.6 * hd + 0.4 * gd);
  }
  const mu = diffs.reduce((a, b) => a + b, 0) / Math.max(1, diffs.length);
  const sigma = Math.sqrt(diffs.reduce((a, b) => a + (b - mu) ** 2, 0) / Math.max(1, diffs.length)) + 1e-6;
  const thr = Math.max(mu + 2.5 * sigma, 0.15);
  const bounds = [0];
  diffs.forEach((d, i) => { if (d >= thr) bounds.push(i + 1); });
  if (bounds[bounds.length - 1] !== n) bounds.push(n);

  let shots = [];
  for (let i = 0; i < bounds.length - 1; i++) {
    const s = bounds[i], e = bounds[i + 1] - 1;
    if (e >= s) shots.push([s, e]);
  }
  const minSec = 1.0, maxSec = 5.0;
  let valid = shots.filter(([s, e]) => (e - s + 1) / fps >= minSec && (e - s + 1) / fps <= maxSec);
  if (!valid.length) {
    // long continuous takes: split into windows of at most maxSec
    const win = Math.max(1, Math.floor(maxSec * fps));
    for (const [s, e] of shots) {
      if ((e - s + 1) / fps <= maxSec) continue;
      for (let ws = s; ws <= e; ws += win) {
        const we = Math.min(ws + win - 1, e);
        if ((we - ws + 1) / fps >= minSec) valid.push([ws, we]);
      }
    }
  }
  if (!valid.length) valid = [[0, n - 1]];

  const scored = valid.map(([s, e]) => {
    const idx = [];
    const k = Math.min(4, e - s + 1);
    for (let j = 0; j < k; j++) idx.push(Math.round(s + (e - s) * (k === 1 ? 0 : j / (k - 1))));
    const changes = [];
    for (let j = 1; j < idx.length; j++) changes.push(meanAbsDiff(grays[idx[j - 1]], grays[idx[j]]) / 50);
    const bgChange = changes.length ? Math.min(1, changes.reduce((a, b) => a + b, 0) / changes.length) : 0.5;
    const stability = 1 - bgChange;
    const dur = (e - s + 1) / fps;
    const durScore = Math.min(1, dur / 3);
    return { start: s, end: e, duration: dur, bgChange, stability, score: 0.8 * stability + 0.2 * durScore };
  });
  scored.sort((a, b) => b.score - a.score);
  const best = scored[0];
  const cutCount = bounds.length - 2;
  return {
    fps,
    totalFrames: n,
    shot: { best_shot_start_frame: best.start, best_shot_end_frame: best.end, fps, score: best.score },
    candidates: scored.slice(0, 3).map((x) => ({ start: x.start, end: x.end, score: Number(x.score.toFixed(3)) })),
    explanations: [
      "Detected " + Math.max(0, cutCount) + " scene cut" + (cutCount === 1 ? "" : "s") + " across " + n + " frames (" + fps.toFixed(2) + " fps).",
      "Chosen shot: frames " + best.start + "-" + best.end + " (" + (best.start / fps).toFixed(1) + "s-" + ((best.end + 1) / fps).toFixed(1) + "s).",
      "Background stability: " + best.stability.toFixed(3) + ", background change: " + best.bgChange.toFixed(3) + ".",
      "Ranked " + scored.length + " candidate shot" + (scored.length === 1 ? "" : "s") + " by background stability (canvas frame differencing).",
    ],
  };
}

// ---------------------------------------------------------------- placement
function productAspect(img) {
  // aspect ratio of the non-transparent content
  const c = makeCanvas(img.naturalWidth || img.width, img.naturalHeight || img.height);
  const ctx = c.getContext("2d", { willReadFrequently: true });
  ctx.drawImage(img, 0, 0);
  const d = ctx.getImageData(0, 0, c.width, c.height).data;
  let minX = c.width, minY = c.height, maxX = -1, maxY = -1, transparent = false;
  for (let y = 0; y < c.height; y++) for (let x = 0; x < c.width; x++) {
    const a = d[(y * c.width + x) * 4 + 3];
    if (a < 250) transparent = true;
    if (a > 16) { if (x < minX) minX = x; if (x > maxX) maxX = x; if (y < minY) minY = y; if (y > maxY) maxY = y; }
  }
  const box = transparent && maxX >= minX ? { x: minX, y: minY, w: maxX - minX + 1, h: maxY - minY + 1 } : { x: 0, y: 0, w: c.width, h: c.height };
  return { ...box, aspect: box.w / Math.max(1, box.h), transparent };
}

export function heuristicPlacement(frameCanvas, productImg) {
  // Find the flattest, emptiest horizontal surface in the background: scan candidate
  // bottom positions and horizontal positions, scoring low texture under and around the
  // product footprint and a visible horizontal edge (surface boundary) near its base.
  const W = frameCanvas.width, H = frameCanvas.height;
  const sw = 240, sh = Math.max(2, Math.round(sw * H / W));
  const c = makeCanvas(sw, sh);
  const ctx = c.getContext("2d", { willReadFrequently: true });
  ctx.drawImage(frameCanvas, 0, 0, sw, sh);
  const g = gray(ctx.getImageData(0, 0, sw, sh).data);
  const grad = new Float32Array(sw * sh);
  for (let y = 1; y < sh - 1; y++) for (let x = 1; x < sw - 1; x++) {
    const i = y * sw + x;
    grad[i] = Math.abs(g[i + 1] - g[i - 1]) + Math.abs(g[i + sw] - g[i - sw]);
  }
  const pa = productAspect(productImg);
  let best = null;
  for (const fh of [0.2, 0.28, 0.36]) {
    const ph = Math.round(sh * fh);
    const pw = Math.max(3, Math.round(ph * pa.aspect));
    for (let by = Math.round(sh * 0.45); by <= sh - 2; by += 3) {
      for (let x = 2; x + pw < sw - 2; x += 3) {
        let tex = 0, cnt = 0;
        for (let y = Math.max(1, by - ph); y < Math.min(sh - 1, by + 2); y++) for (let xx = x; xx < x + pw; xx++) { tex += grad[y * sw + xx]; cnt++; }
        tex /= Math.max(1, cnt);
        // surface line just below the base: reward a horizontal edge there
        let edge = 0, ec = 0;
        for (let xx = x; xx < x + pw; xx++) { const i = Math.min(sh - 2, by + 1) * sw + xx; edge += Math.abs(g[i + sw] - g[i - sw]); ec++; }
        edge /= Math.max(1, ec);
        const centreBias = Math.abs((x + pw / 2) / sw - 0.5) * 6;
        const score = -tex + 0.15 * edge - centreBias + (by / sh) * 2;
        if (!best || score > best.score) best = { score, x, by, pw, ph, tex };
      }
    }
  }
  const sx = W / sw, sy = H / sh;
  const x1 = Math.round(best.x * sx), x2 = Math.round((best.x + best.pw) * sx);
  const y2 = Math.round(best.by * sy), y1 = Math.round((best.by - best.ph) * sy);
  return {
    bbox: { x1, y1: Math.max(0, y1), x2, y2 },
    trace: [{ iteration: 0, bbox: { x: +(x1 / W).toFixed(2), y: +(Math.max(0, y1) / H).toFixed(2), width: +((x2 - x1) / W).toFixed(2), height: +((y2 - Math.max(0, y1)) / H).toFixed(2) }, approved: true, reason: "Heuristic placement on the flattest empty background surface (no xAI key).", issues: "" }],
  };
}

function extractJson(text) {
  const m = (text || "").replace(/```json|```/g, "").match(/\{[\s\S]*\}/);
  if (!m) throw new Error("No JSON in model response");
  return JSON.parse(m[0]);
}

function normBox(b) {
  if (Array.isArray(b) && b.length === 4) b = { x: b[0], y: b[1], width: b[2], height: b[3] };
  b = Object.fromEntries(Object.entries(b || {}).map(([k, v]) => [k.toLowerCase(), Number(v)]));
  if (b.width == null && b.x2 != null) b = { x: b.x1, y: b.y1, width: b.x2 - b.x1, height: b.y2 - b.y1 };
  let vals = { x: b.x, y: b.y, width: b.width, height: b.height };
  if (Object.values(vals).some((v) => !isFinite(v))) throw new Error("Bad bounding box");
  const mx = Math.max(...Object.values(vals).map(Math.abs));
  if (mx > 1.5) { const s = mx <= 100 ? 100 : 1000; vals = Object.fromEntries(Object.entries(vals).map(([k, v]) => [k, v / s])); }
  const x = Math.min(Math.max(vals.x, 0), 0.98), y = Math.min(Math.max(vals.y, 0), 0.98);
  return { x, y, width: Math.min(Math.max(vals.width, 0.02), 1 - x), height: Math.min(Math.max(vals.height, 0.02), 1 - y) };
}

async function chat(key, messages) {
  const res = await fetch(XAI + "/chat/completions", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
    body: JSON.stringify({ model: "grok-4.3", temperature: 0, max_tokens: 1024, response_format: { type: "json_object" }, messages }),
  });
  if (!res.ok) throw new Error("xAI request failed: HTTP " + res.status + " " + (await res.text()).slice(0, 160));
  const data = await res.json();
  return data.choices[0].message.content;
}

function canvasToDataUrl(canvas, type = "image/jpeg", q = 0.88) {
  return canvas.toDataURL(type, q);
}

export function drawProduct(ctx, productImg, bbox) {
  const pa = productAspect(productImg);
  const bw = bbox.x2 - bbox.x1, bh = bbox.y2 - bbox.y1;
  // fit inside the box keeping aspect, bottom-centred
  const s = Math.min(bw / pa.w, bh / pa.h);
  const dw = pa.w * s, dh = pa.h * s;
  const dx = bbox.x1 + (bw - dw) / 2, dy = bbox.y2 - dh;
  // soft contact shadow
  ctx.save();
  ctx.filter = "blur(4px)";
  ctx.fillStyle = "rgba(0,0,0,0.32)";
  ctx.beginPath();
  ctx.ellipse(dx + dw / 2, dy + dh - dh * 0.01, dw * 0.55, Math.max(2, dh * 0.045), 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
  ctx.drawImage(productImg, pa.x, pa.y, pa.w, pa.h, dx, dy, dw, dh);
}

function fitBoxToProduct(bbox, productImg, W, H) {
  const pa = productAspect(productImg);
  const bw = bbox.x2 - bbox.x1, bh = bbox.y2 - bbox.y1;
  if (bw <= 0 || bh <= 0) return bbox;
  let nh = Math.max(bh, bw / pa.aspect);
  if (nh > H * 0.6) nh = H * 0.6;
  const nw = nh * pa.aspect;
  const cx = (bbox.x1 + bbox.x2) / 2;
  const x1 = Math.round(Math.max(0, Math.min(W - nw, cx - nw / 2)));
  const y1 = Math.round(Math.max(0, Math.min(H - nh, bbox.y2 - nh)));
  return { x1, y1, x2: Math.round(x1 + nw), y2: Math.round(y1 + nh) };
}

export async function aiPlacement(frameCanvas, productImg, productDesc, key, onProgress = () => {}) {
  const W = frameCanvas.width, H = frameCanvas.height;
  const frameUrl = canvasToDataUrl(frameCanvas);
  const trace = [];
  let prev = null, feedback = "", last = null;
  for (let step = 0; step < 4; step++) {
    onProgress(step);
    const sys = step === 0
      ? "You are an AI marketing assistant specialised in realistic product placement. Place a " + productDesc + " naturally in the image. Rules: must be in the BACKGROUND, must sit on a visible surface, must NOT float, must not cover people. Coordinates are normalised (0..1). Return ONLY JSON: {\"placement_reason\": \"...\", \"support_surface\": \"...\", \"bounding_box\": {\"x\": float, \"y\": float, \"width\": float, \"height\": float}}"
      : "You are an AI marketing assistant specialised in realistic product placement. The previous placement of the " + productDesc + " had issues; adjust it. Rules: background, on a surface, not floating. Coordinates are normalised (0..1). Return ONLY JSON: {\"placement_reason\": \"...\", \"support_surface\": \"...\", \"bounding_box\": {\"x\": float, \"y\": float, \"width\": float, \"height\": float}}";
    let user = step === 0 ? "Place the " + productDesc + " in the image" : "Adjust the " + productDesc + " placement based on previous issues. Previous bbox that had issues: " + JSON.stringify(prev) + (feedback ? "\nCritic feedback on the previous placement: " + feedback : "");
    let box;
    try {
      const out = await chat(key, [
        { role: "system", content: sys },
        { role: "user", content: [{ type: "text", text: user }, { type: "image_url", image_url: { url: frameUrl } }] },
      ]);
      box = normBox(extractJson(out).bounding_box);
    } catch (e) {
      if (step === 0 && !last) throw e;
      break;
    }
    last = box;
    const px = { x1: Math.round(box.x * W), y1: Math.round(box.y * H), x2: Math.round((box.x + box.width) * W), y2: Math.round((box.y + box.height) * H) };
    const fitted = fitBoxToProduct(px, productImg, W, H);
    const pc = makeCanvas(W, H);
    const pctx = pc.getContext("2d");
    pctx.drawImage(frameCanvas, 0, 0);
    drawProduct(pctx, productImg, fitted);
    let verdict;
    try {
      const out = await chat(key, [
        { role: "system", content: "You verify whether an inserted product placement is physically believable. The product (" + productDesc + ") must rest on a visible support surface, not float, not be cut off by the frame edge, and not sit mostly on a person. Be strict. Return ONLY JSON: {\"valid\": true, \"reason\": \"...\", \"issues\": \"...\"}" },
        { role: "user", content: [{ type: "text", text: "Evaluate the product placement. Current bbox: " + JSON.stringify(box) }, { type: "image_url", image_url: { url: canvasToDataUrl(pc) } }] },
      ]);
      verdict = extractJson(out);
    } catch {
      verdict = { valid: true, reason: "Critic unavailable; keeping the proposed placement." };
    }
    const approved = verdict.valid === true || verdict.valid === "true";
    trace.push({ iteration: step, bbox: box, approved, reason: String(verdict.reason || ""), issues: String(verdict.issues || "") });
    if (approved) return { bbox: fitted, trace };
    prev = box;
    feedback = [verdict.reason, verdict.issues].filter(Boolean).join(" ");
  }
  if (!last) throw new Error("Placement failed");
  const px = { x1: Math.round(last.x * W), y1: Math.round(last.y * H), x2: Math.round((last.x + last.width) * W), y2: Math.round((last.y + last.height) * H) };
  return { bbox: fitBoxToProduct(px, productImg, W, H), trace };
}

// ---------------------------------------------------------------- blending (xAI image editing)
export async function aiBlend(frameCanvas, pastedCanvas, productImg, bbox, productDesc, key) {
  const W = frameCanvas.width, H = frameCanvas.height;
  const marked = makeCanvas(W, H);
  const mctx = marked.getContext("2d");
  mctx.drawImage(pastedCanvas, 0, 0);
  mctx.strokeStyle = "#ff00ff";
  mctx.lineWidth = 3;
  mctx.strokeRect(bbox.x1, bbox.y1, bbox.x2 - bbox.x1, bbox.y2 - bbox.y1);
  const pa = productAspect(productImg);
  const ref = makeCanvas(pa.w, pa.h);
  const rctx = ref.getContext("2d");
  rctx.fillStyle = "#fff";
  rctx.fillRect(0, 0, pa.w, pa.h);
  rctx.drawImage(productImg, pa.x, pa.y, pa.w, pa.h, 0, 0, pa.w, pa.h);
  const ratio = W / H;
  const ratios = { "1:1": 1, "16:9": 16 / 9, "9:16": 9 / 16, "4:3": 4 / 3, "3:4": 3 / 4, "3:2": 1.5, "2:3": 2 / 3 };
  const aspect = Object.keys(ratios).reduce((a, b) => Math.abs(Math.log(ratios[a] / ratio)) < Math.abs(Math.log(ratios[b] / ratio)) ? a : b);
  const res = await fetch(XAI + "/images/edits", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: "Bearer " + key },
    body: JSON.stringify({
      model: "grok-imagine-image",
      prompt: "The first image is a video frame. A " + productDesc + " has been roughly pasted inside the magenta rectangle. The second image is the reference photo of that " + productDesc + ". Re-render the " + productDesc + " inside the rectangle so it looks like a real object in the scene: match the reference product, the scene's lighting, perspective and colour tone, add a natural contact shadow, and remove the magenta rectangle. Keep the product entirely inside the rectangle area. Do not change anything else in the frame.",
      images: [{ type: "image_url", url: canvasToDataUrl(marked) }, { type: "image_url", url: canvasToDataUrl(ref) }],
      aspect_ratio: aspect,
      response_format: "b64_json",
    }),
  });
  if (!res.ok) throw new Error("xAI image edit failed: HTTP " + res.status);
  const item = (await res.json()).data[0];
  const src = item.b64_json ? "data:image/png;base64," + item.b64_json : item.url;
  const gen = await loadImage(src);
  const g = makeCanvas(W, H);
  const gctx = g.getContext("2d", { willReadFrequently: true });
  gctx.drawImage(gen, 0, 0, W, H);

  const m = Math.max(4, Math.round(0.08 * Math.max(bbox.x2 - bbox.x1, bbox.y2 - bbox.y1)));
  const rx1 = Math.max(0, bbox.x1 - m), ry1 = Math.max(0, bbox.y1 - m), rx2 = Math.min(W, bbox.x2 + m), ry2 = Math.min(H, bbox.y2 + m);
  const a = frameCanvas.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data;
  const b = gctx.getImageData(0, 0, W, H).data;
  const p = pastedCanvas.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data;
  let outIn = 0, outTot = 0, changed = 0, prodTot = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
    const i = (y * W + x) * 4;
    const dScene = Math.abs(b[i] - a[i]) + Math.abs(b[i + 1] - a[i + 1]) + Math.abs(b[i + 2] - a[i + 2]) > 40;
    const inside = x >= rx1 && x < rx2 && y >= ry1 && y < ry2;
    if (!inside) { outTot++; if (dScene) outIn++; }
    const isProd = Math.abs(p[i] - a[i]) + Math.abs(p[i + 1] - a[i + 1]) + Math.abs(p[i + 2] - a[i + 2]) > 30;
    if (isProd) { prodTot++; if (dScene) changed++; }
  }
  const outside = outIn / Math.max(1, outTot), covered = changed / Math.max(1, prodTot);
  if (outside > 0.04 || covered < 0.35) throw new Error("xAI edit rejected (scene redrawn or product missing); using the pasted product");

  const out = makeCanvas(W, H);
  const octx = out.getContext("2d");
  octx.drawImage(frameCanvas, 0, 0);
  const mask = makeCanvas(W, H);
  const mk = mask.getContext("2d");
  mk.filter = "blur(" + Math.max(2, Math.round(m / 2)) + "px)";
  mk.fillStyle = "#fff";
  mk.fillRect(rx1, ry1, rx2 - rx1, ry2 - ry1);
  gctx.globalCompositeOperation = "destination-in";
  gctx.drawImage(mask, 0, 0);
  octx.drawImage(g, 0, 0);
  return out;
}

// ---------------------------------------------------------------- rendering
function pickMime() {
  const types = ["video/mp4;codecs=avc1.42E01E", "video/mp4", "video/webm;codecs=vp9", "video/webm;codecs=vp8", "video/webm"];
  for (const t of types) if (window.MediaRecorder && MediaRecorder.isTypeSupported(t)) return t;
  return "";
}

export async function renderVideo(video, placedCanvas, bbox, shot, fps, onProgress = () => {}) {
  const W = video.videoWidth, H = video.videoHeight;
  const c = makeCanvas(W, H);
  const ctx = c.getContext("2d");
  const patch = makeCanvas(W, H);
  patch.getContext("2d").drawImage(placedCanvas, 0, 0, W, H);
  const m = Math.max(4, Math.round(0.08 * Math.max(bbox.x2 - bbox.x1, bbox.y2 - bbox.y1)));
  const rx1 = Math.max(0, bbox.x1 - m), ry1 = Math.max(0, bbox.y1 - m), rx2 = Math.min(W, bbox.x2 + m), ry2 = Math.min(H, bbox.y2 + m);
  const start = shot.best_shot_start_frame, end = shot.best_shot_end_frame;
  const mime = pickMime();
  if (!mime) throw new Error("This browser cannot record video (MediaRecorder unsupported)");
  const stream = c.captureStream(0);
  const track = stream.getVideoTracks()[0];
  const rec = new MediaRecorder(stream, { mimeType: mime, videoBitsPerSecond: 6_000_000 });
  const chunks = [];
  rec.ondataavailable = (e) => { if (e.data && e.data.size) chunks.push(e.data); };
  const stopped = new Promise((resolve) => { rec.onstop = resolve; });
  rec.start(250);

  await seek(video, 0);
  let count = 0;
  const drawFrame = (mediaTime) => {
    const idx = Math.round(mediaTime * fps);
    ctx.drawImage(video, 0, 0, W, H);
    if (idx >= start && idx <= end) ctx.drawImage(patch, rx1, ry1, rx2 - rx1, ry2 - ry1, rx1, ry1, rx2 - rx1, ry2 - ry1);
    if (track.requestFrame) track.requestFrame();
    count++;
  };
  await new Promise((resolve, reject) => {
    const useRvfc = typeof video.requestVideoFrameCallback === "function";
    let done = false;
    const finish = () => { if (!done) { done = true; video.pause(); resolve(); } };
    video.onended = finish;
    if (useRvfc) {
      const cb = (now, meta) => {
        drawFrame(meta.mediaTime);
        onProgress(Math.min(1, meta.mediaTime / video.duration));
        if (video.ended) { finish(); return; }
        video.requestVideoFrameCallback(cb);
      };
      video.requestVideoFrameCallback(cb);
    } else {
      const timer = setInterval(() => {
        drawFrame(video.currentTime);
        onProgress(Math.min(1, video.currentTime / video.duration));
        if (video.ended) { clearInterval(timer); finish(); }
      }, 1000 / fps);
    }
    video.play().catch((e) => reject(e));
    setTimeout(finish, (video.duration + 10) * 1000);
  });
  await new Promise((r) => setTimeout(r, 300));
  rec.stop();
  await stopped;
  const type = mime.split(";")[0];
  return { blob: new Blob(chunks, { type }), ext: type.includes("mp4") ? "mp4" : "webm", frames: count };
}

// ---------------------------------------------------------------- full run
export async function runPipeline({ videoFile, productFile, productDesc, apiKey, onStatus = () => {} }) {
  const videoUrl = URL.createObjectURL(videoFile);
  const productUrl = URL.createObjectURL(productFile);
  const video = await loadVideo(videoUrl);
  const productImg = await loadImage(productUrl);

  onStatus("analyzing", 5, "Analysing scene structure");
  const sel = await selectShot(video, (p) => onStatus("analyzing", 5 + Math.round(p * 20), "Analysing scene structure"));
  const { fps, shot } = sel;

  onStatus("extracting", 28, "Extracting the placement frame");
  const mid = Math.floor((shot.best_shot_start_frame + shot.best_shot_end_frame) / 2);
  await seek(video, Math.min(video.duration - 0.001, (mid + 0.5) / fps));
  const W = video.videoWidth, H = video.videoHeight;
  const frame = makeCanvas(W, H);
  frame.getContext("2d").drawImage(video, 0, 0, W, H);

  onStatus("placing", 35, apiKey ? "Positioning product with xAI vision" : "Finding a stable placement surface");
  let placement, source;
  if (apiKey) {
    try {
      placement = await aiPlacement(frame, productImg, productDesc, apiKey);
      source = "llm";
    } catch (e) {
      console.warn("xAI placement failed, using heuristic:", e);
      placement = heuristicPlacement(frame, productImg);
      source = "heuristic";
    }
  } else {
    placement = heuristicPlacement(frame, productImg);
    source = "heuristic";
  }
  const bbox = placement.bbox;

  const pasted = makeCanvas(W, H);
  const pctx = pasted.getContext("2d");
  pctx.drawImage(frame, 0, 0);
  drawProduct(pctx, productImg, bbox);

  let placed = pasted, blend = "paste";
  if (apiKey) {
    onStatus("placing", 50, "Blending product into the scene with xAI image editing");
    try {
      for (let attempt = 0; attempt < 2; attempt++) {
        try {
          placed = await aiBlend(frame, pasted, productImg, bbox, productDesc, apiKey);
          blend = "xai";
          break;
        } catch (e) {
          console.warn(String(e) + (attempt === 0 ? " (retrying once)" : ""));
        }
      }
    } catch (e) {
      console.warn(String(e));
    }
  }

  const bboxImg = makeCanvas(W, H);
  const bctx = bboxImg.getContext("2d");
  bctx.drawImage(frame, 0, 0);
  bctx.strokeStyle = "#ff00ff";
  bctx.lineWidth = 3;
  bctx.strokeRect(bbox.x1, bbox.y1, bbox.x2 - bbox.x1, bbox.y2 - bbox.y1);

  onStatus("rendering", 60, "Rendering output video");
  const out = await renderVideo(video, placed, bbox, shot, fps, (p) => onStatus("rendering", 60 + Math.round(p * 38), "Rendering output video"));
  onStatus("completed", 100, "");
  return {
    video_url: URL.createObjectURL(out.blob),
    blob: out.blob,
    ext: out.ext,
    shot: { ...shot, explanations: sel.explanations },
    candidates: sel.candidates,
    bbox,
    placement_source: source,
    blend_backend: blend,
    placement_trace: placement.trace,
    background_url: frame.toDataURL("image/png"),
    bbox_image_url: bboxImg.toDataURL("image/png"),
    placed_image_url: placed.toDataURL("image/png"),
  };
}

// Identify an object in a frame for "find this object" when a key is saved.
export async function identifyObject(frameDataUrl, prompt, key) {
  const out = await chat(key, [
    { role: "system", content: "Identify the product the user asks about in the image. Return JSON only: {\"product_name\": \"...\", \"search_query\": \"concise shopping search query, 2-6 words\"}" },
    { role: "user", content: [{ type: "text", text: prompt }, { type: "image_url", image_url: { url: frameDataUrl } }] },
  ]);
  return extractJson(out);
}

export async function frameAt(videoUrl, t) {
  const v = await loadVideo(videoUrl);
  await seek(v, Math.max(0, Math.min(v.duration - 0.001, t)));
  const c = makeCanvas(v.videoWidth, v.videoHeight);
  c.getContext("2d").drawImage(v, 0, 0);
  return c.toDataURL("image/jpeg", 0.88);
}
