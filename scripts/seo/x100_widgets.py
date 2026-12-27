"""Mockup generator and embeddable widget pages for the Billboard Slots 100x build (used by build_100x.py)."""

SCENES = [("podcast", "Podcast Studio Wall"), ("gaming", "Gaming Desk Monitor"), ("tech", "Tech Review Shelf"),
          ("kitchen", "Kitchen Counter"), ("gym", "Gym Wall"), ("talking", "Minimalist Talking-Head Wall")]
SCENE_OPTS = "".join(f'<option value="{s}">{n}</option>' for s, n in SCENES)

MOCKUP_BODY = """        <section class="lp-calc x-mock" aria-labelledby="mk-h">
          <h2 id="mk-h">Design your background billboard mockup</h2>
          <div class="lp-calc-grid">
            <div class="lp-fields tg-fields">
              <label>Studio scene
                <select id="mk-scene">""" + SCENE_OPTS + """</select>
              </label>
              <label>Or upload your own frame or background photo <span class="tg-note" style="font-weight:400">optional</span>
                <input id="mk-photo" type="file" accept="image/*" />
              </label>
              <label>Brand name
                <input id="mk-brand" type="text" maxlength="40" placeholder="e.g. Northwind Audio" autocomplete="off" />
              </label>
              <label>Short tagline <span class="tg-note" style="font-weight:400">optional</span>
                <input id="mk-tag" type="text" maxlength="60" placeholder="e.g. Sound that moves with you" autocomplete="off" />
              </label>
              <label>Brand accent colour
                <input id="mk-color" type="color" value="#8e2fe3" />
              </label>
              <label>Brand logo <span class="tg-note" style="font-weight:400">optional</span>
                <input id="mk-logo" type="file" accept="image/*" />
              </label>
              <fieldset class="tg-checks" id="mk-pos">
                <legend>Placement position</legend>
                <label><input type="radio" name="mk-pos" value="left" /> Left</label>
                <label><input type="radio" name="mk-pos" value="center" checked /> Center</label>
                <label><input type="radio" name="mk-pos" value="right" /> Right</label>
              </fieldset>
              <label>Slot size <span class="tg-note" style="font-weight:400"><output id="mk-scale-out">100%</output></span>
                <input id="mk-scale" type="range" min="50" max="150" step="5" value="100" />
              </label>
              <div class="tg-actions">
                <button type="button" class="tg-btn" id="mk-download">Download Mockup PNG</button>
                <button type="button" class="tg-btn tg-ghost" id="mk-share">Copy Shareable Link</button>
                <button type="button" class="tg-btn tg-ghost" id="mk-reset">Reset uploads</button>
              </div>
              <p class="tg-status" id="mk-status" role="status"></p>
            </div>
            <div class="x-preview">
              <canvas id="mk-canvas" width="1280" height="720" role="img" aria-label="Live mockup preview of a brand billboard slot in a creator video frame"></canvas>
              <p class="tg-note">The downloaded PNG is 1280×720. Shareable links keep the scene, text, colour, position and size; uploaded photos and logos are not included in the link.</p>
            </div>
          </div>
        </section>
"""

MOCKUP_JS = r"""<script>
(function () {
  var W = 1280, H = 720;
  var c = document.getElementById('mk-canvas'), x = c.getContext('2d');
  var photo = null, logo = null;
  function $(id) { return document.getElementById(id); }
  function pos() { var r = document.querySelector('input[name="mk-pos"]:checked'); return r ? r.value : 'center'; }
  function rr(x0, y0, w, h, r) {
    x.beginPath(); x.moveTo(x0 + r, y0); x.arcTo(x0 + w, y0, x0 + w, y0 + h, r); x.arcTo(x0 + w, y0 + h, x0, y0 + h, r);
    x.arcTo(x0, y0 + h, x0, y0, r); x.arcTo(x0, y0, x0 + w, y0, r); x.closePath();
  }
  function rect(col, a, b, w, h) { x.fillStyle = col; x.fillRect(a, b, w, h); }
  function grad(cols, horiz) {
    var g = horiz ? x.createLinearGradient(0, 0, W, 0) : x.createLinearGradient(0, 0, 0, H);
    cols.forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g;
  }
  function person(cx, top, scale, shirt) {
    x.save(); x.translate(cx, top); x.scale(scale, scale);
    x.fillStyle = shirt; x.beginPath(); x.moveTo(-190, 720); x.quadraticCurveTo(-170, 250, -70, 215); x.lineTo(70, 215); x.quadraticCurveTo(170, 250, 190, 720); x.closePath(); x.fill();
    x.fillStyle = '#d9a57c'; x.fillRect(-32, 150, 64, 80);
    x.fillStyle = '#e3b48d'; x.beginPath(); x.ellipse(0, 100, 78, 98, 0, 0, Math.PI * 2); x.fill();
    x.fillStyle = '#3a2a22'; x.beginPath(); x.ellipse(0, 52, 82, 62, 0, Math.PI, Math.PI * 2); x.fill();
    x.restore();
  }
  function cover(img) {
    var s = Math.max(W / img.width, H / img.height), w = img.width * s, h = img.height * s;
    x.drawImage(img, (W - w) / 2, (H - h) / 2, w, h);
  }
  var scenes = {
    podcast: function () {
      rect(grad([[0, '#2b2236'], [1, '#1a1422']]), 0, 0, W, H);
      for (var i = 0; i < 8; i++) {
        var px = 40 + i * 155;
        rect(i % 2 ? '#3a2d49' : '#342843', px, 50, 120, 470);
        x.strokeStyle = 'rgba(255,255,255,0.06)'; x.lineWidth = 3;
        for (var k = 0; k < 9; k++) { x.beginPath(); x.moveTo(px + 8, 70 + k * 50); x.lineTo(px + 112, 70 + k * 50); x.stroke(); }
      }
      x.fillStyle = 'rgba(240,43,158,0.18)'; x.fillRect(0, 0, 420, H);
      x.fillStyle = 'rgba(142,47,227,0.22)'; x.fillRect(860, 0, 420, H);
      rect('#4a3526', 0, 560, W, 160); rect('#5c4331', 0, 552, W, 14);
      x.fillStyle = '#111'; x.fillRect(250, 470, 12, 90); x.beginPath(); x.arc(256, 440, 26, 0, Math.PI * 2); x.fill();
      x.fillRect(1018, 470, 12, 90); x.beginPath(); x.arc(1024, 440, 26, 0, Math.PI * 2); x.fill();
      person(640, 300, 0.95, '#2f4a6b');
    },
    gaming: function () {
      rect('#171a24', 0, 0, W, H);
      var strip = x.createLinearGradient(0, 0, W, 0); strip.addColorStop(0, '#8e2fe3'); strip.addColorStop(0.5, '#f02b9e'); strip.addColorStop(1, '#3ad1ff');
      x.fillStyle = strip; x.fillRect(0, 0, W, 14);
      rect('#0f1118', 380, 110, 520, 320); rect('#232a44', 396, 126, 488, 288);
      x.fillStyle = 'rgba(58,209,255,0.25)'; x.beginPath(); x.moveTo(396, 414); x.lineTo(560, 200); x.lineTo(700, 330); x.lineTo(884, 160); x.lineTo(884, 414); x.closePath(); x.fill();
      rect('#262a36', 0, 520, W, 200); rect('#323746', 0, 512, W, 12);
      rect('#0d0f14', 520, 540, 240, 26);
      x.fillStyle = '#20232d'; x.beginPath(); x.arc(150, 470, 60, Math.PI, 0); x.fill(); x.fillRect(90, 470, 120, 50);
      rect('#1c1f28', 1060, 380, 120, 140);
      person(300, 330, 0.9, '#3b2d5c');
    },
    tech: function () {
      rect(grad([[0, '#f1ece4'], [1, '#ddd3c5']]), 0, 0, W, H);
      [150, 330].forEach(function (sy) {
        rect('#8a6a4a', 60, sy, 1160, 16);
        var cols = ['#c9f23a', '#ffffff', '#ffa62b', '#d9c4ee', '#9fd3e8', '#f5f0e6'];
        for (var i = 0; i < 6; i++) { var bx = 90 + i * 190; rect(cols[i], bx, sy - 90, 120, 90); rect('rgba(0,0,0,0.12)', bx, sy - 90, 120, 12); }
      });
      rect('#b9976f', 0, 560, W, 160); rect('#caa982', 0, 552, W, 12);
      person(640, 330, 0.95, '#334155');
    },
    kitchen: function () {
      rect('#eef2f0', 0, 0, W, H);
      x.strokeStyle = '#d6dedb'; x.lineWidth = 3;
      for (var i = 0; i <= 16; i++) { x.beginPath(); x.moveTo(i * 80, 0); x.lineTo(i * 80, 420); x.stroke(); }
      for (var j = 0; j <= 6; j++) { x.beginPath(); x.moveTo(0, j * 70); x.lineTo(W, j * 70); x.stroke(); }
      rect('#f7f7f5', 40, 0, 300, 210); rect('#e6e6e2', 940, 0, 300, 210);
      x.fillStyle = '#b9bcb8'; x.fillRect(330, 100, 12, 50); x.fillRect(950, 100, 12, 50);
      rect('#cfd6d2', 0, 420, W, 140);
      rect('#e3e6e4', 0, 560, W, 160); rect('#bfc6c2', 0, 552, W, 12);
      x.fillStyle = '#9aa39e'; for (var d = 0; d < 5; d++) x.fillRect(120 + d * 240, 610, 120, 8);
      x.fillStyle = '#4f8a4a'; x.beginPath(); x.ellipse(1120, 380, 50, 40, 0, 0, Math.PI * 2); x.fill(); rect('#b56b45', 1095, 400, 50, 40);
      person(560, 320, 0.95, '#e7e2d8');
    },
    gym: function () {
      rect(grad([[0, '#3b3f46'], [1, '#2a2d33']]), 0, 0, W, H);
      x.strokeStyle = 'rgba(255,255,255,0.05)'; x.lineWidth = 2;
      for (var i = 0; i < 10; i++) { x.beginPath(); x.moveTo(0, i * 60); x.lineTo(W, i * 60); x.stroke(); }
      rect('#1f2126', 0, 600, W, 120);
      rect('#555a63', 80, 300, 16, 300); rect('#555a63', 300, 300, 16, 300); rect('#6b707a', 60, 320, 276, 12);
      x.fillStyle = '#111'; x.fillRect(50, 300, 26, 52); x.fillRect(320, 300, 26, 52);
      ['#ffa62b', '#c9f23a', '#f02b9e'].forEach(function (col, k) { x.fillStyle = col; x.beginPath(); x.arc(1010 + k * 80, 560, 30, 0, Math.PI * 2); x.fill(); });
      person(640, 300, 1.0, '#1f2937');
    },
    talking: function () {
      rect(grad([[0, '#f6f1ea'], [1, '#e8dfd3']]), 0, 0, W, H);
      var glow = x.createRadialGradient(640, 300, 50, 640, 300, 620); glow.addColorStop(0, 'rgba(255,255,255,0.55)'); glow.addColorStop(1, 'rgba(255,255,255,0)');
      x.fillStyle = glow; x.fillRect(0, 0, W, H);
      x.fillStyle = '#6f9a5a'; x.beginPath(); x.ellipse(120, 470, 60, 110, -0.3, 0, Math.PI * 2); x.fill(); x.beginPath(); x.ellipse(170, 500, 50, 90, 0.3, 0, Math.PI * 2); x.fill();
      rect('#c98b63', 100, 540, 80, 70);
      rect('#d8cfc2', 0, 640, W, 80);
      person(640, 290, 1.0, '#5b4b8a');
    }
  };
  function slot() {
    var brand = $('mk-brand').value.trim() || 'Your Brand';
    var tag = $('mk-tag').value.trim();
    var col = $('mk-color').value || '#8e2fe3';
    var sc = Number($('mk-scale').value) / 100;
    var w = 420 * sc, h = 230 * sc;
    var p = pos(), m = 70;
    var sx = p === 'left' ? m : p === 'right' ? W - m - w : (W - w) / 2;
    var sy = 70;
    x.save();
    x.shadowColor = 'rgba(0,0,0,0.35)'; x.shadowBlur = 28; x.shadowOffsetY = 10;
    rr(sx, sy, w, h, 14 * sc); x.fillStyle = '#ffffff'; x.fill();
    x.restore();
    x.save(); rr(sx, sy, w, h, 14 * sc); x.clip();
    x.fillStyle = col; x.fillRect(sx, sy, w, 18 * sc);
    x.fillStyle = col; x.fillRect(sx, sy + h - 14 * sc, w, 14 * sc);
    var tx = sx + w / 2, ty = sy + h / 2;
    if (logo) {
      var lh = 70 * sc, lw = logo.width * (lh / logo.height);
      if (lw > w * 0.6) { lw = w * 0.6; lh = logo.height * (lw / logo.width); }
      x.drawImage(logo, tx - lw / 2, sy + 36 * sc, lw, lh);
      ty = sy + 36 * sc + lh + 44 * sc;
    }
    x.fillStyle = '#1d1430'; x.textAlign = 'center'; x.textBaseline = 'middle';
    var size = Math.round(54 * sc);
    x.font = '600 ' + size + 'px Fredoka, Inter, sans-serif';
    while (x.measureText(brand).width > w - 50 * sc && size > 16) { size -= 2; x.font = '600 ' + size + 'px Fredoka, Inter, sans-serif'; }
    x.fillText(brand, tx, logo ? ty : ty - (tag ? 16 * sc : 0));
    if (tag) {
      x.fillStyle = '#4a3d5c'; var ts = Math.round(26 * sc);
      x.font = '500 ' + ts + 'px Inter, sans-serif';
      while (x.measureText(tag).width > w - 50 * sc && ts > 12) { ts -= 1; x.font = '500 ' + ts + 'px Inter, sans-serif'; }
      x.fillText(tag, tx, (logo ? ty : ty - 16 * sc) + 50 * sc);
    }
    x.restore();
  }
  function frame() {
    x.save();
    var v = x.createRadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, W * 0.7); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,0.28)');
    x.fillStyle = v; x.fillRect(0, 0, W, H);
    x.strokeStyle = 'rgba(255,255,255,0.35)'; x.lineWidth = 6; x.strokeRect(14, 14, W - 28, H - 28);
    var label = 'Preview via billboardslots.com';
    x.font = '600 22px Inter, sans-serif'; var tw = x.measureText(label).width;
    x.fillStyle = 'rgba(15,10,25,0.62)'; rr(W - tw - 56, H - 62, tw + 36, 40, 20); x.fill();
    x.fillStyle = '#ffffff'; x.textAlign = 'left'; x.textBaseline = 'middle'; x.fillText(label, W - tw - 38, H - 41);
    x.restore();
  }
  function draw() {
    x.clearRect(0, 0, W, H);
    if (photo) cover(photo); else (scenes[$('mk-scene').value] || scenes.podcast)();
    slot(); frame();
    $('mk-scale-out').textContent = $('mk-scale').value + '%';
  }
  function loadFile(input, cb) {
    var f = input.files && input.files[0]; if (!f) return;
    var img = new Image(); img.onload = function () { cb(img); draw(); }; img.src = URL.createObjectURL(f);
  }
  function status(t) { $('mk-status').textContent = t; }
  function restore() {
    var q = new URLSearchParams(location.search);
    var s = q.get('scene'); if (s && scenes[s]) $('mk-scene').value = s;
    if (q.get('brand') !== null) $('mk-brand').value = q.get('brand');
    if (q.get('tag') !== null) $('mk-tag').value = q.get('tag');
    var col = q.get('color'); if (col && /^#[0-9a-f]{6}$/i.test(col)) $('mk-color').value = col;
    var p = q.get('pos'); if (p) { var r = document.querySelector('input[name="mk-pos"][value="' + p.replace(/[^a-z]/g, '') + '"]'); if (r) r.checked = true; }
    var sc = Number(q.get('scale')); if (q.get('scale') && isFinite(sc) && sc >= 50 && sc <= 150) $('mk-scale').value = sc;
  }
  ['mk-scene', 'mk-brand', 'mk-tag', 'mk-color', 'mk-scale'].forEach(function (id) { $(id).addEventListener('input', draw); });
  document.querySelectorAll('input[name="mk-pos"]').forEach(function (r) { r.addEventListener('change', draw); });
  $('mk-photo').addEventListener('change', function () { loadFile(this, function (img) { photo = img; }); });
  $('mk-logo').addEventListener('change', function () { loadFile(this, function (img) { logo = img; }); });
  $('mk-reset').addEventListener('click', function () { photo = null; logo = null; $('mk-photo').value = ''; $('mk-logo').value = ''; draw(); status('Uploads cleared.'); });
  $('mk-download').addEventListener('click', function () {
    draw();
    c.toBlob(function (b) {
      if (!b) { status('Could not create the PNG. Try again.'); return; }
      var a = document.createElement('a'); a.href = URL.createObjectURL(b);
      a.download = 'billboard-slot-mockup-' + ($('mk-brand').value.trim() || 'preview').toLowerCase().replace(/[^a-z0-9]+/g, '-') + '.png';
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
      status('Mockup PNG downloaded (1280×720).');
    }, 'image/png');
  });
  $('mk-share').addEventListener('click', function () {
    var q = new URLSearchParams();
    q.set('scene', $('mk-scene').value);
    if ($('mk-brand').value.trim()) q.set('brand', $('mk-brand').value.trim());
    if ($('mk-tag').value.trim()) q.set('tag', $('mk-tag').value.trim());
    q.set('color', $('mk-color').value); q.set('pos', pos()); q.set('scale', $('mk-scale').value);
    var url = location.origin + location.pathname + '?' + q.toString();
    var done = function () { status('Shareable link copied.'); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () { window.prompt('Copy this link', url); });
    else window.prompt('Copy this link', url);
  });
  restore();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(draw, draw); else draw();
})();
</script>"""

# ------------------------------------------------------------------ embeds
EMBED_CSS = """
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1d1430;background:#fff;font-size:15px;line-height:1.45}
.w{padding:14px;max-width:100%}
h1{font-family:Fredoka,Inter,sans-serif;font-weight:600;font-size:20px;margin:0 0 10px}
label{display:flex;flex-direction:column;gap:4px;font-weight:600;font-size:14px;min-width:0}
input,select{font:inherit;font-weight:400;padding:9px 10px;border:1.5px solid #e4dced;border-radius:9px;background:#fff;width:100%;min-width:0;color:#1d1430}
input::placeholder{color:#9a90a8;opacity:1}
input:focus,select:focus{outline:2px solid #8e2fe3;outline-offset:1px}
.g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.out{margin-top:12px;border:1px solid #e4dced;border-radius:12px;background:#faf6fc;padding:10px 12px}
.out div{display:flex;justify-content:space-between;gap:10px;padding:4px 0;border-bottom:1px solid #ece4f3}
.out div:last-child{border-bottom:none}
.out strong{color:#6d1fc0;text-align:right;overflow-wrap:anywhere}
.note{font-size:12px;color:#5b4f6b;margin:8px 0 0}
.pw{display:block;margin-top:10px;font-size:13px;font-weight:600;color:#6d1fc0;text-decoration:none}
.pw:hover{text-decoration:underline}
table{width:100%;border-collapse:collapse;font-size:13px;margin-top:6px}
th,td{text-align:left;padding:6px;border-bottom:1px solid #ece4f3;vertical-align:top;overflow-wrap:anywhere}
th{background:#faf6fc}
@media (max-width:420px){.g{grid-template-columns:minmax(0,1fr)}}
"""

FONTS = """<link rel="preload" href="/fonts/inter-latin.ttf" as="font" type="font/ttf" crossorigin />"""


def embed_doc(title, desc, path, body, js="", extra_css=""):
    return f"""<!doctype html>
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
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta name="robots" content="noindex, follow" />
    <link rel="canonical" href="https://billboardslots.com{path}" />
    {FONTS}
    <style>{EMBED_CSS}{extra_css}</style>
  </head>
  <body>
    <div class="w">
{body}
      <a class="pw" href="https://billboardslots.com/" target="_blank" rel="noopener">Powered by billboardslots.com</a>
    </div>
{js}
  </body>
</html>
"""


RATE_BODY = """      <h1>Sponsorship Rate Estimator</h1>
      <div class="g">
        <label>Platform
          <select id="r-plat"><option value="12,30">YouTube</option><option value="5,15">TikTok</option><option value="6,18">Instagram Reels</option><option value="18,40">Podcast</option><option value="4,12">Twitch</option><option value="15,45">Newsletter</option></select>
        </label>
        <label>Average views per post
          <input id="r-views" type="number" inputmode="numeric" min="0" step="any" placeholder="e.g. 20000" />
        </label>
        <label>Low CPM ($) <span style="font-weight:400">optional</span>
          <input id="r-low" type="number" inputmode="decimal" min="0" step="any" placeholder="uses platform range" />
        </label>
        <label>High CPM ($) <span style="font-weight:400">optional</span>
          <input id="r-high" type="number" inputmode="decimal" min="0" step="any" placeholder="uses platform range" />
        </label>
      </div>
      <div class="out" aria-live="polite">
        <div><span>Estimated sponsored segment</span><strong id="r-seg">–</strong></div>
        <div><span>Background billboard slot (per video)</span><strong id="r-slot">–</strong></div>
      </div>
      <p class="note">Illustrative market planning ranges (not cited studies). Background slot shown at 30–50% of a sponsored segment.</p>"""

RATE_JS = r"""<script>
(function () {
  function $(id) { return document.getElementById(id); }
  function n(id) { var v = $(id).value.trim(); if (v === '') return null; var x = Number(v); return isFinite(x) && x >= 0 ? x : null; }
  function m(v) { return new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(v); }
  function calc() {
    var views = n('r-views');
    if (views === null) { $('r-seg').textContent = '–'; $('r-slot').textContent = '–'; return; }
    var d = $('r-plat').value.split(','), lo = n('r-low'), hi = n('r-high');
    lo = lo === null ? Number(d[0]) : lo; hi = hi === null ? Number(d[1]) : hi;
    if (hi < lo) { var t = lo; lo = hi; hi = t; }
    var a = views * lo / 1000, b = views * hi / 1000;
    $('r-seg').textContent = m(a) + ' – ' + m(b);
    $('r-slot').textContent = m(a * 0.3) + ' – ' + m(b * 0.5);
  }
  ['r-plat', 'r-views', 'r-low', 'r-high'].forEach(function (id) { $(id).addEventListener('input', calc); });
  calc();
})();
</script>"""

DOOH_BODY = """      <h1>Digital Billboard vs Creator Billboard Slots</h1>
      <div class="g">
        <label>Campaign budget ($)
          <input id="d-budget" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 10000" />
        </label>
        <label>Street billboard CPM ($)
          <input id="d-dooh" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 8" />
        </label>
        <label>Creator slot CPM ($)
          <input id="d-cr" type="number" inputmode="decimal" min="0" step="any" placeholder="e.g. 20" />
        </label>
      </div>
      <div class="out" aria-live="polite">
        <div><span>Street digital billboard impressions</span><strong id="d-o1">–</strong></div>
        <div><span>Creator billboard slot views</span><strong id="d-o2">–</strong></div>
      </div>
      <table>
        <thead><tr><th>Factor</th><th>Street DOOH</th><th>Creator slots</th></tr></thead>
        <tbody>
          <tr><td>Audience</td><td>People passing a screen</td><td>A creator's niche audience</td></tr>
          <tr><td>Lifetime</td><td>Ends with the flight</td><td>Videos keep being watched</td></tr>
          <tr><td>Tracking</td><td>Estimated impressions</td><td>Views, links and codes</td></tr>
        </tbody>
      </table>
      <p class="note">Estimates use your own budget and CPM assumptions. Illustrative planning only.</p>"""

DOOH_JS = r"""<script>
(function () {
  function $(id) { return document.getElementById(id); }
  function n(id) { var v = $(id).value.trim(); if (v === '') return null; var x = Number(v); return isFinite(x) && x > 0 ? x : null; }
  function f(v) { return new Intl.NumberFormat('en-US', { maximumFractionDigits: 0 }).format(v); }
  function calc() {
    var b = n('d-budget'), d = n('d-dooh'), c = n('d-cr');
    $('d-o1').textContent = (b !== null && d !== null) ? f(b / d * 1000) : '–';
    $('d-o2').textContent = (b !== null && c !== null) ? f(b / c * 1000) : '–';
  }
  ['d-budget', 'd-dooh', 'd-cr'].forEach(function (id) { $(id).addEventListener('input', calc); });
  calc();
})();
</script>"""

BADGE_BODY = """      <h1>Sponsor Badge Generator</h1>
      <div class="g">
        <label>Creator handle
          <input id="b-handle" type="text" maxlength="40" placeholder="e.g. @desksetupweekly" autocomplete="off" />
        </label>
        <label>Niche <span style="font-weight:400">optional</span>
          <input id="b-niche" type="text" maxlength="40" placeholder="e.g. Tech reviews" autocomplete="off" />
        </label>
        <label>Platform
          <select id="b-plat"><option value="">Choose a platform (optional)</option><option>YouTube</option><option>TikTok</option><option>Instagram</option><option>Twitch</option><option>Podcast</option></select>
        </label>
        <label>Badge style
          <select id="b-style"><option value="purple">Purple</option><option value="dark">Dark</option><option value="lime">Lime</option></select>
        </label>
      </div>
      <p class="note" style="margin-top:12px">Preview</p>
      <div id="b-preview" style="margin-top:6px"></div>
      <label style="margin-top:12px">HTML badge code
        <textarea id="b-code" rows="5" readonly style="font:12px ui-monospace,Menlo,monospace;padding:8px;border:1.5px solid #e4dced;border-radius:9px;width:100%;resize:vertical"></textarea>
      </label>
      <button type="button" id="b-copy" style="margin-top:8px;font:inherit;font-weight:600;padding:9px 14px;border-radius:9px;border:1.5px solid #8e2fe3;background:#8e2fe3;color:#fff;cursor:pointer">Copy HTML Badge Code</button>
      <span id="b-status" role="status" style="font-size:13px;color:#3d7a12;font-weight:600;margin-left:8px"></span>"""

BADGE_JS = r"""<script>
(function () {
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var styles = {
    purple: 'background:linear-gradient(100deg,#8e2fe3,#e0219a);color:#ffffff;border:2px solid #8e2fe3;',
    dark: 'background:#1d1430;color:#ffffff;border:2px solid #c9f23a;',
    lime: 'background:#c9f23a;color:#1d1430;border:2px solid #1d1430;'
  };
  function build() {
    var h = $('b-handle').value.trim() || '@yourhandle';
    var niche = $('b-niche').value.trim(), plat = $('b-plat').value;
    var sub = [niche, plat].filter(Boolean).join(' · ');
    var html = '<a href="https://billboardslots.com/creator-billboard-slots/" target="_blank" rel="noopener" style="display:inline-block;max-width:100%;padding:10px 16px;border-radius:14px;font:600 15px Inter,Arial,sans-serif;text-decoration:none;' + styles[$('b-style').value] + '">'
      + '<span style="display:block;font-size:12px;letter-spacing:.04em;text-transform:uppercase;opacity:.9">Background Billboard Slots Open for Sponsors</span>'
      + '<span style="display:block;font-size:17px;margin-top:2px">' + esc(h) + '</span>'
      + (sub ? '<span style="display:block;font-size:13px;font-weight:500;margin-top:2px">' + esc(sub) + '</span>' : '')
      + '<span style="display:block;font-size:11px;font-weight:500;margin-top:4px;opacity:.85">via billboardslots.com</span></a>';
    $('b-preview').innerHTML = html;
    $('b-code').value = html;
  }
  ['b-handle', 'b-niche', 'b-plat', 'b-style'].forEach(function (id) { $(id).addEventListener('input', build); });
  $('b-copy').addEventListener('click', function () {
    var t = $('b-code').value, done = function () { $('b-status').textContent = 'Copied'; };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, function () { $('b-code').select(); document.execCommand('copy'); done(); });
    else { $('b-code').select(); document.execCommand('copy'); done(); }
  });
  build();
})();
</script>"""

EMBEDS = [
    ("/embed/rate-calculator/", "Sponsorship Rate Estimator Widget | Billboard Slots",
     "Embeddable sponsorship rate estimator for creator and agency websites.", RATE_BODY, RATE_JS),
    ("/embed/dooh-compare/", "Digital Billboard vs Creator Billboard Slots Widget | Billboard Slots",
     "Embeddable comparison of street digital billboards and creator billboard slots.", DOOH_BODY, DOOH_JS),
    ("/embed/sponsor-badge/", "Background Billboard Slots Sponsor Badge | Billboard Slots",
     "Embeddable badge showing a creator's background billboard slots are open for sponsors.", BADGE_BODY, BADGE_JS),
]
