/* Billboard Slots v2: Streaming Digital Billboard (100 brands) + unlimited 24/7 3-reel Slot Machine.
 * Free promotional arcade. No payment, no purchase and no real-money prizes. */
(function () {
  "use strict";
  var root = document.getElementById("bs-arcade");
  if (!root || root.getAttribute("data-ready")) return;
  root.setAttribute("data-ready", "1");
  var MODE = root.getAttribute("data-mode") || "full";
  var SEED = { id: "google", kind: "brand", brand: "Google", tagline: "Search, AI and cloud", category: "Tech", url: "https://www.google.com/", accent: "#4285F4" };
  var CFG = window.BS_MONETIZATION || {};
  var EMAIL = CFG.contactEmail || "hello@billboardslots.com";
  var WEBHOOK = String(CFG.webhookUrl || "").trim();
  var SITE = "https://billboardslots.com";
  var SYMBOLS = ["🎬", "📣", "⭐", "🚀", "💎", "🎯", "🎰", "🍒"];
  var ACCENTS = { purple: "#8E2FE3", pink: "#F02B9E", lime: "#C9F23A", orange: "#FFA62B" };
  var JACKPOT_ODDS = 1 / 5.5;

  function lsGet(k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function safeUrl(u) { try { var x = new URL(String(u || "").trim()); return x.protocol === "https:" && x.hostname.indexOf(".") > 0 ? x.href : ""; } catch { return ""; } }
  function clean(s, max) { return String(s || "").replace(/[<>]/g, "").trim().slice(0, max); }
  function domainOf(u) { try { return new URL(u).hostname.replace(/^www\./, ""); } catch { return ""; } }
  function safeAccent(a) { return ACCENTS[a] || (/^#[0-9a-f]{6}$/i.test(a || "") ? a : ACCENTS.purple); }
  function safeImg(d) { return typeof d === "string" && /^data:image\/(png|jpeg|webp);base64,[a-z0-9+/=]+$/i.test(d) ? d : ""; }
  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return Promise.reject(new Error("clipboard unavailable"));
  }
  function download(name, href) { var a = document.createElement("a"); a.href = href; a.download = name; document.body.appendChild(a); a.click(); a.remove(); }
  function downloadJson(name, obj) {
    var url = URL.createObjectURL(new Blob([JSON.stringify(obj, null, 2)], { type: "application/json" }));
    download(name, url); setTimeout(function () { URL.revokeObjectURL(url); }, 1500);
  }
  function postWebhook(payload) {
    if (!/^https:\/\//i.test(WEBHOOK)) return Promise.resolve(false);
    return fetch(WEBHOOK, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.ok; }, function () { return false; });
  }

  /* ---------------- state ---------------- */
  var S = lsGet("bs-arcade-v2", null) || {};
  S.spins = S.spins || 0; S.wins = S.wins || 0; S.streak = S.streak || 0; S.best = S.best || 0;
  S.unclaimed = S.unclaimed || 0; S.banked = S.banked || 0;
  if (S.unclaimed > 0) { S.banked += S.unclaimed; S.unclaimed = 0; } // v7: wins auto-bank
  function save() { lsSet("bs-arcade-v2", S); }
  var turbo = lsGet("bs-arcade-turbo", false) === true;
  var DROP_TEXT = "<b>Upload ad image or logo (Optional)</b><br />Optional — skip to auto-use a sleek stock billboard creative<br />PNG, JPG, WebP or SVG";
  var soundOn = lsGet("bs-spin-sound", false) === true;

  /* v9: data-driven product-placement video catalog (viral launch video first; user-won ads insert in front).
   * Adding any future video with { id, kind: "video", brand, productName, productUrl/url, video, poster, hasAudio, durationMs }
   * (add burnedInPlacement: true when the video file already shows its own product placement badge)
   * automatically inherits synced sound autoplay and click-anywhere product linking. */
  var VIDEO_ADS = [
    { id: "earthset-nikon", kind: "video", brand: "Nikon", productName: "Nikon Z Series Mirrorless", tagline: "Only One Chance in This Lifetime · Artemis II Earthset · Nikon", category: "Cameras", url: "https://www.nikon.com/", productUrl: "https://www.nikon.com/", video: "/assets/ads/earthset-nikon.mp4?v=4", poster: "/assets/ads/earthset-nikon.jpg", hasAudio: true, durationMs: 53000, accent: "#FFD600", portrait: true, burnedInPlacement: true },
    { id: "artemis-omega-launch", kind: "video", brand: "OMEGA", productName: "OMEGA Speedmaster Moonwatch", tagline: "Artemis I Moon Launch · Speedmaster Moonwatch", category: "Watches", url: "https://www.omegawatches.com/", productUrl: "https://www.omegawatches.com/", video: "/assets/ads/artemis-omega-launch.mp4?v=4", poster: "/assets/ads/artemis-omega-launch.jpg", hasAudio: true, durationMs: 46500, accent: "#D4AF69", burnedInPlacement: true },
    { id: "bbb-gopro-flight", kind: "video", brand: "GoPro", productName: "GoPro HERO Action Cameras", tagline: "Big Buck Bunny · Flying squirrel stunt", category: "Cameras", url: "https://gopro.com/", productUrl: "https://gopro.com/", video: "/assets/ads/bbb-gopro-flight.mp4?v=4", poster: "/assets/ads/bbb-gopro-flight.jpg", hasAudio: true, durationMs: 42500, accent: "#00A3E0", burnedInPlacement: true },
    { id: "earthshine-apple", kind: "video", brand: "Apple", productName: "Apple iPhone", tagline: "Earthshine · Artemis II · Christina Koch · Apple iPhone", category: "Phones", url: "https://www.apple.com/iphone/", productUrl: "https://www.apple.com/iphone/", video: "/assets/ads/earthshine-apple.mp4?v=2", poster: "/assets/ads/earthshine-apple.jpg", hasAudio: true, durationMs: 19300, accent: "#F5F5F7", portrait: true, burnedInPlacement: true },
    { id: "icebucket-adidas", kind: "video", brand: "adidas", productName: "adidas Originals", tagline: "Matt Damon Ice Bucket Challenge · adidas Originals", category: "Apparel", url: "https://www.adidas.com/", productUrl: "https://www.adidas.com/", video: "/assets/ads/icebucket-adidas.mp4", poster: "/assets/ads/icebucket-adidas.jpg", hasAudio: true, durationMs: 114500, accent: "#000000", portrait: true },
    { id: "porsche-tunnel", kind: "video", brand: "Porsche", productName: "Porsche 911 GT3", tagline: "911 GT3 · Midnight Tokyo run", category: "Automotive", url: "https://www.porsche.com/", productUrl: "https://www.porsche.com/", video: "/assets/ads/porsche-tunnel.mp4", poster: "/assets/ads/porsche-tunnel.jpg", hasAudio: false, durationMs: 6000, accent: "#D5001C" },
    { id: "tesla-alps", kind: "video", brand: "Tesla", productName: "Tesla Cybertruck", tagline: "Cybertruck · Alpine snow run", category: "Automotive", url: "https://www.tesla.com/", productUrl: "https://www.tesla.com/", video: "/assets/ads/tesla-alps.mp4", poster: "/assets/ads/tesla-alps.jpg", hasAudio: false, durationMs: 6000, accent: "#E82127" },
    { id: "nike-rain-court", kind: "video", brand: "Nike", productName: "Nike Air", tagline: "Nike Air · Midnight rain court", category: "Apparel", url: "https://www.nike.com/", productUrl: "https://www.nike.com/", video: "/assets/ads/nike-rain-court.mp4", poster: "/assets/ads/nike-rain-court.jpg", hasAudio: false, durationMs: 6000, accent: "#FF6A00" }
  ];
  function safeAsset(u) { return typeof u === "string" && /^\/assets\/[a-z0-9_./-]+\.(mp4|webm|jpg|jpeg|png|webp)(\?v=[0-9]+)?$/i.test(u) ? u : ""; }
  function slotProductUrl(v) { return safeUrl((v && (v.productUrl || v.url)) || ""); }
  function videoAds() { return VIDEO_ADS.filter(function (v) { return slotProductUrl(v) && safeAsset(v.video); }); }
  var videoSoundOn = lsGet("bs-video-sound", true) !== false;
  var videoSoundBlocked = false;

  /* ---------------- markup ---------------- */
  var wrap = el("div", "bsa bsa-v2");
  wrap.innerHTML =
    '<section class="bsa-board bsa-v3" id="bsa-board" data-testid="streaming-billboard" aria-label="Live digital billboard showing one ad at a time">' +
      '<div class="bsa-stage bsa-stage-v4" id="bsa-stage" data-testid="ad-stage">' + seedAdHtml() +
        '<span class="bsa-count-badge" id="bsa-live" data-testid="live-pill">1/100</span>' +
        '<button type="button" class="bsa-video-sound" id="bsa-video-sound" data-testid="video-sound-toggle" aria-label="Toggle video sound" aria-pressed="true" hidden><span aria-hidden="true">🔊</span> <span class="bsa-video-sound-label">Sound On</span></button>' +
        '<button type="button" class="bsa-nav bsa-nav-prev" id="bsa-prev" aria-label="Previous ad">‹</button><button type="button" class="bsa-nav bsa-nav-next" id="bsa-next" aria-label="Next ad">›</button>' +
        '<div class="bsa-progress" aria-hidden="true"><span id="bsa-progress-bar"></span></div>' +
      '</div>' +
    '</section>' +
    '<section class="bsa-machine" id="bsa-machine" data-testid="spin-machine" aria-label="6-reel slot machine with two paylines">' +
      '<div class="bsa-console-left">' +
        '<div class="bsa-reels bsa-reels-6" aria-hidden="true"><span class="bsa-line bsa-line-l bsa-line-1">L1</span><span class="bsa-line bsa-line-r bsa-line-1">L1</span><span class="bsa-line bsa-line-l bsa-line-2">L2</span><span class="bsa-line bsa-line-r bsa-line-2">L2</span><div class="bsa-reel" data-reel="0"><span>🎬</span></div><div class="bsa-reel" data-reel="1"><span>📣</span></div><div class="bsa-reel" data-reel="2"><span>⭐</span></div><div class="bsa-reel" data-reel="3"><span>💎</span></div><div class="bsa-reel" data-reel="4"><span>🎯</span></div><div class="bsa-reel" data-reel="5"><span>🚀</span></div></div>' +
        '<button type="button" class="bsa-spin" id="bsa-spin" data-testid="spin-button"><span class="bsa-spin-word">SPIN</span><span class="bsa-result" id="bsa-result" role="status" aria-live="polite">Unlimited spins, 24/7. Match 3 symbols to win a billboard slot.</span></button>' +
      '</div>' +
      '<div class="bsa-console-right">' +
        '<div class="bsa-hud">' +
          '<div class="bsa-pill"><b id="bsa-spins" data-testid="spin-count">0</b><span>Spins</span></div>' +
          '<div class="bsa-pill"><b id="bsa-wins" data-testid="win-count">0</b><span>Wins</span></div>' +
          '<div class="bsa-pill"><b id="bsa-streak">0</b><span>Streak</span></div>' +
          '<button type="button" class="bsa-pill" id="bsa-banked" data-testid="banked-pill" title="Launch or manage banked ads"><b id="bsa-banked-n">0</b><span>Banked</span><span class="bsa-plus" id="bsa-plus" aria-hidden="true">+1 BANKED!</span></button>' +
        '</div>' +
        '<div class="bsa-controls">' +
          '<button type="button" class="bsa-chip" id="bsa-turbo" aria-pressed="false"><span aria-hidden="true">⚡</span> Turbo<span class="bsa-chip-state">: Off</span></button>' +
          '<button type="button" class="bsa-chip" id="bsa-sound" aria-pressed="false"><span aria-hidden="true">🔊</span> Sound<span class="bsa-chip-state">: Off</span></button>' +
          '<button type="button" class="bsa-chip" id="bsa-share"><span aria-hidden="true">↗</span> Share</button>' +
          '<button type="button" class="bsa-chip bsa-claim" id="bsa-claim-open" data-testid="claim-button"><span aria-hidden="true">★</span> Claim<span class="bsa-claim-n" id="bsa-claim-n"></span></button>' +
        '</div>' +
      '</div>' +
    '</section>' +
    '<p class="bsa-note">Demo placements. Brands shown are not affiliated with Billboard Slots.</p>';
  root.appendChild(wrap);

  var modal = el("div", "bsa-modal");
  modal.hidden = true;
  modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); modal.setAttribute("aria-labelledby", "bsa-modal-h");
  var swatches = Object.keys(ACCENTS).map(function (k) {
    return '<button type="button" class="bsa-swatch" data-accent="' + k + '" aria-pressed="false" aria-label="' + k + '" style="background:' + ACCENTS[k] + ';color:' + ACCENTS[k] + '"></button>';
  }).join("");
  modal.innerHTML =
    '<div class="bsa-dialog">' +
      '<button type="button" class="bsa-close" id="bsa-close" aria-label="Close">×</button>' +
      '<h3 id="bsa-modal-h">JACKPOT! <span class="g">YOU WON A BILLBOARD SLOT</span></h3>' +
      '<div class="bsa-tabs" role="tablist">' +
        '<button type="button" class="bsa-tab" role="tab" id="bsa-tab-launch" aria-selected="true" aria-controls="bsa-pane-launch">Launch Live Now</button>' +
        '<button type="button" class="bsa-tab" role="tab" id="bsa-tab-bank" aria-selected="false" aria-controls="bsa-pane-bank">Save Banked Credits</button>' +
      '</div>' +
      '<div id="bsa-pane-launch" role="tabpanel">' +
        '<div id="bsa-launch-form">' +
          '<div class="bsa-launch">' +
            '<label class="bsa-drop" id="bsa-drop" data-testid="ad-drop">' +
              '<input type="file" id="bsa-file" accept="image/png,image/jpeg,image/webp,image/svg+xml" aria-label="Upload ad image or logo (Optional)" />' +
              '<img id="bsa-thumb" alt="Ad image preview" hidden />' +
              '<span id="bsa-drop-text">' + DROP_TEXT + '</span>' +
            '</label>' +
            '<form class="bsa-form" id="bsa-ad-form" novalidate>' +
              '<label>Brand / Project Name<input id="bsa-c-brand" type="text" maxlength="40" placeholder="e.g. Your brand name" autocomplete="organization" /></label>' +
              '<label>Short Ad Headline<input id="bsa-c-headline" type="text" maxlength="55" placeholder="e.g. Handmade mugs for coffee lovers" /></label>' +
              '<label>Clickable Destination URL<input id="bsa-c-url" type="url" inputmode="url" placeholder="https://yourbrand.com" /></label>' +
              '<div><div style="font-weight:600;font-size:13.5px;margin-bottom:5px">Accent Colour</div><div class="bsa-swatches" id="bsa-swatches" role="group" aria-label="Accent colour">' + swatches + '</div></div>' +
              '<p class="bsa-err" id="bsa-c-err" role="alert"></p>' +
              '<button type="submit" class="bsa-btn bsa-btn-lime" data-testid="launch-ad">Put My Ad on the Billboard Now</button>' +
            '</form>' +
          '</div>' +
        '</div>' +
        '<div id="bsa-launch-done" hidden data-testid="launch-done">' +
          '<p>Your ad is now streaming on the digital billboard above. Share it or send your claim to Billboard Slots.</p>' +
          '<div class="bsa-done-actions">' +
            '<button type="button" class="bsa-btn bsa-btn-lime" id="bsa-png">Download Winner Card (PNG)</button>' +
            '<a class="bsa-btn bsa-btn-ghost" id="bsa-postx" href="#" target="_blank" rel="noopener noreferrer">Share on X</a>' +
            '<button type="button" class="bsa-btn bsa-btn-ghost" id="bsa-preview">Copy Shareable Preview Link</button>' +
            '<a class="bsa-btn bsa-btn-ghost" id="bsa-mail" href="#">Send Claim via Email</a>' +
            '<button type="button" class="bsa-btn bsa-btn-ghost" id="bsa-json">Download JSON Claim Packet</button>' +
            '<button type="button" class="bsa-btn bsa-btn-pink" id="bsa-keep">Keep Spinning</button>' +
          '</div>' +
          '<p class="bsa-status" id="bsa-launch-status" role="status" aria-live="polite"></p>' +
        '</div>' +
      '</div>' +
      '<div id="bsa-pane-bank" role="tabpanel" hidden>' +
        '<p>Every jackpot is banked automatically. Register once to save your name and email with your stacked Banked Ads, then launch them whenever you like.</p>' +
        '<form class="bsa-form" id="bsa-reg-form" novalidate>' +
          '<label>Name or handle<input id="bsa-r-name" type="text" maxlength="40" placeholder="e.g. @yourhandle" autocomplete="nickname" /></label>' +
          '<label>Email<input id="bsa-r-email" type="email" inputmode="email" maxlength="120" placeholder="e.g. you@example.com" autocomplete="email" /></label>' +
          '<p class="bsa-err" id="bsa-r-err" role="alert"></p>' +
        '</form>' +
        '<p id="bsa-reg-known" hidden></p>' +
        '<button type="button" class="bsa-btn bsa-btn-lime" id="bsa-bank-btn" data-testid="bank-credit">Save / Register Banked Credits</button>' +
        '<p style="margin-top:12px">Banked Ads: <span class="bsa-bank-count" id="bsa-bank-total">0</span></p>' +
        '<div class="bsa-done-actions">' +
          '<button type="button" class="bsa-btn bsa-btn-ghost" id="bsa-receipt">Download Credit Receipt (JSON)</button>' +
          '<button type="button" class="bsa-btn bsa-btn-pink" id="bsa-bank-keep">Keep Spinning</button>' +
        '</div>' +
        '<p class="bsa-status" id="bsa-bank-status" role="status" aria-live="polite"></p>' +
      '</div>' +
    '</div>';
  document.body.appendChild(modal);
  var canvas = el("canvas", "bsa-canvas"); canvas.hidden = true; document.body.appendChild(canvas);
  var $ = function (id) { return document.getElementById(id); };

  /* ---------------- billboard (v3: one full-bleed rotating ad) ---------------- */
  var pool = [], idx = 0, currentId = null;
  var ROTATE_MS = 6000;
  var spotStart = 0;
  var timer = null, hoverPause = false, touchPause = false, holdUntil = 0;
  var stage = $("bsa-stage");
  function clicks() { return lsGet("bs-wall-clicks", {}) || {}; }
  function myAds() { return lsGet("bs-billboard-my-ads", []) || []; }

  function b64decode(q) {
    var s = q.replace(/-/g, "+").replace(/_/g, "/");
    while (s.length % 4) s += "=";
    return JSON.parse(decodeURIComponent(escape(atob(s))));
  }
  function previewFromUrl() {
    var q = new URLSearchParams(location.search).get("preview");
    if (!q) return null;
    try {
      var d = b64decode(q), url = safeUrl(d.u);
      if (!url || !d.b) return null;
      return { id: "preview", kind: "winner", brand: clean(d.b, 40), tagline: clean(d.h, 55), url: url, accent: ACCENTS[d.a] || ACCENTS.purple, img: "" };
    } catch { return null; }
  }

  /* Built-in stock billboard creative: self-contained inline SVG, tinted with the ad accent. */
  function stockSvg(slot) {
    var a = safeAccent(slot.accent);
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" preserveAspectRatio="xMidYMid slice">' +
      '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + a + '" stop-opacity=".95"/><stop offset="1" stop-color="#0b0616"/></linearGradient>' +
      '<radialGradient id="r" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>' +
      '<rect width="600" height="600" fill="url(#g)"/>' +
      '<g fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="3">' +
      '<circle cx="300" cy="290" r="230"/><circle cx="300" cy="290" r="180"/><circle cx="300" cy="290" r="130"/></g>' +
      '<g stroke="' + a + '" stroke-opacity=".9" stroke-width="6" stroke-linecap="round">' +
      '<path d="M40 520 L200 360"/><path d="M400 120 L560 40"/><path d="M470 560 L580 450"/></g>' +
      '<g fill="#fff" fill-opacity=".12"><rect x="60" y="60" width="120" height="18" rx="9"/><rect x="60" y="92" width="70" height="18" rx="9"/></g>' +
      '<circle cx="300" cy="290" r="200" fill="url(#r)"/>' +
      '<g fill="#C9F23A" fill-opacity=".9"><circle cx="120" cy="420" r="7"/><circle cx="500" cy="200" r="7"/><circle cx="470" cy="480" r="5"/></g>' +
      '</svg>';
    return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
  }

  function adCard(slot) {
    var url = slotProductUrl(slot);
    if (!url) return null;
    var vid = slot.kind === "video" ? safeAsset(slot.video) : "";
    if (vid) return videoCard(slot, url, vid);
    var winner = slot.kind === "winner";
    var a = el("a", "bsa-ad" + (winner ? " is-winner" : "") + (slot.isNew ? " is-new" : ""));
    a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer";
    a.setAttribute("data-slot-id", slot.id);
    a.setAttribute("data-brand-tile", winner ? "winner" : "brand");
    a.setAttribute("data-testid", "billboard-ad");
    a.style.setProperty("--a", safeAccent(slot.accent));
    var img = safeImg(slot.img);
    var stock = !img;
    if (winner && stock) a.classList.add("is-stock");
    if (winner && img) a.classList.add("has-upload");
    a.setAttribute("aria-label", (winner ? "Winner ad: " : "") + slot.brand + " — visit " + domainOf(url));

    var visual = el("span", "bsa-ad-visual" + (img ? " has-img" : " is-stock"));
    var art = document.createElement("img");
    art.src = img || stockSvg(slot);
    art.alt = img ? slot.brand + " ad image" : "";
    if (!img) art.setAttribute("aria-hidden", "true");
    art.decoding = "async";
    visual.appendChild(art);
    if (!img) visual.appendChild(el("span", "bsa-ad-letter", (slot.brand || "?").trim().charAt(0).toUpperCase()));
    a.appendChild(visual);

    a.appendChild(el("span", "bsa-ad-shade"));
    var body = el("span", "bsa-ad-body");
    body.appendChild(el("span", "bsa-ad-brand", slot.brand));
    body.appendChild(el("span", "bsa-ad-head", slot.tagline || slot.pitch || ""));
    a.appendChild(body);
    if (winner) a.appendChild(el("span", "bsa-winner-badge", "WINNER"));
    a.addEventListener("click", function () {
      var cc = clicks(); cc[slot.id] = (cc[slot.id] || 0) + 1; lsSet("bs-wall-clicks", cc); renderClicks();
      try { fetch("https://abacus.jasoncameron.dev/hit/billboardslots.com/wall-" + encodeURIComponent(slot.id), { method: "GET", keepalive: true }).catch(function () {}); } catch { /* optional */ }
    });
    return a;
  }
  function videoCard(slot, url, vid) {
    var productLabel = slot.productName || slot.brand;
    var a = el("a", "bsa-ad is-video");
    a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer";
    a.setAttribute("data-slot-id", slot.id);
    a.setAttribute("data-brand-tile", "video");
    a.setAttribute("data-product-url", url);
    a.setAttribute("data-has-audio", slot.hasAudio === false ? "false" : "true");
    if (slot.portrait) a.classList.add("is-portrait");
    a.setAttribute("data-testid", "billboard-ad");
    a.style.setProperty("--a", safeAccent(slot.accent));
    a.setAttribute("aria-label", "Visit " + productLabel + " — featured product placement (" + domainOf(url) + ")");
    var v = document.createElement("video");
    v.className = "bsa-video" + (slot.portrait ? " is-portrait" : "");
    // Start muted so autoplay is always allowed; sound is switched on by applyVideoSound()
    // once the browser permits audible playback (immediately, or on the first user gesture).
    v.muted = true; v.defaultMuted = true; v.loop = true; v.autoplay = true; v.playsInline = true;
    v.setAttribute("muted", "");
    v.setAttribute("autoplay", ""); v.setAttribute("loop", "");
    v.setAttribute("playsinline", ""); v.setAttribute("webkit-playsinline", "");
    v.setAttribute("preload", "auto"); v.setAttribute("disablepictureinpicture", "");
    v.setAttribute("aria-hidden", "true"); v.tabIndex = -1;
    var poster = safeAsset(slot.poster); if (poster) v.poster = poster;
    v.src = vid;
    // Blurred, always-muted copy fills the tall Reels-style stage behind the full 16:9 video.
    var bg = document.createElement("video");
    bg.className = "bsa-video-bg" + (slot.portrait ? " is-portrait" : "");
    bg.muted = true; bg.defaultMuted = true; bg.loop = true; bg.autoplay = true; bg.playsInline = true;
    bg.setAttribute("muted", ""); bg.setAttribute("autoplay", ""); bg.setAttribute("loop", "");
    bg.setAttribute("playsinline", ""); bg.setAttribute("webkit-playsinline", "");
    bg.setAttribute("preload", "auto"); bg.setAttribute("aria-hidden", "true"); bg.tabIndex = -1;
    if (poster) bg.poster = poster;
    bg.src = vid;
    bg.addEventListener("loadeddata", function () { var bp = bg.play(); if (bp && bp.catch) bp.catch(function () {}); });
    v.addEventListener("timeupdate", function () {
      if (bg.paused && !v.paused) { var bp = bg.play(); if (bp && bp.catch) bp.catch(function () {}); }
      if (Math.abs(bg.currentTime - v.currentTime) > 0.35) { try { bg.currentTime = v.currentTime; } catch { /* ignore */ } }
    });
    a.appendChild(bg);
    a.appendChild(v);
    // Exactly one ad per video: videos that already carry a burned-in product placement
    // (burnedInPlacement: true in videoRotation) skip the HTML identifier pill; all others show it.
    if (slot.burnedInPlacement === true || MODE === "home") {
      a.setAttribute("data-burned-in", "true");
    } else {
      var pill = el("span", "bsa-brand-pill");
      pill.appendChild(el("b", null, productLabel));
      pill.appendChild(document.createTextNode(" · " + domainOf(url) + " "));
      pill.appendChild(el("span", "bsa-brand-arrow", "↗"));
      a.appendChild(pill);
    }
    a.addEventListener("click", function () {
      var cc = clicks(); cc[slot.id] = (cc[slot.id] || 0) + 1; lsSet("bs-wall-clicks", cc);
      try { fetch("https://abacus.jasoncameron.dev/hit/billboardslots.com/wall-" + encodeURIComponent(slot.id), { method: "GET", keepalive: true }).catch(function () {}); } catch { /* optional */ }
    });
    return a;
  }
  /* v10 sound engine: muted-first autoplay, then audible playback as soon as policy allows.
   * videoUnlocked becomes true after the first user activation; until then a blocked unmute
   * shows the prominent "Tap for Sound" pill and the next tap/click/key anywhere unlocks it. */
  var videoUnlocked = false;
  function activeCard() { return stage && stage.querySelector(".bsa-ad[data-testid='billboard-ad']"); }
  function activeVideo() {
    var c = activeCard();
    return c ? c.querySelector("video.bsa-video") : null;
  }
  function cardHasAudio(card) { return Boolean(card && card.getAttribute("data-has-audio") !== "false"); }
  function setVideoMuted(v, m) {
    if (!v) return;
    if (m) { v.muted = true; v.defaultMuted = true; v.setAttribute("muted", ""); }
    else { v.removeAttribute("muted"); v.defaultMuted = false; v.muted = false; v.volume = 1; }
  }
  function updateVideoSoundUi() {
    var btn = $("bsa-video-sound");
    if (!btn) return;
    var card = activeCard();
    var isVid = Boolean(card && card.classList.contains("is-video"));
    btn.hidden = !isVid;
    if (!isVid) return;
    var icon = btn.querySelector("span[aria-hidden]");
    var lbl = btn.querySelector(".bsa-video-sound-label");
    var v = activeVideo();
    btn.classList.remove("is-needs-tap");
    if (!cardHasAudio(card)) {
      btn.setAttribute("aria-pressed", "false");
      btn.setAttribute("aria-label", "This video has no sound track");
      if (icon) icon.textContent = "🔇";
      if (lbl) lbl.textContent = "No audio";
    } else if (!videoSoundOn) {
      btn.setAttribute("aria-pressed", "false");
      btn.setAttribute("aria-label", "Turn video sound on");
      if (icon) icon.textContent = "🔇";
      if (lbl) lbl.textContent = "Sound Off";
    } else if (videoSoundBlocked || (v && v.muted)) {
      btn.classList.add("is-needs-tap");
      btn.setAttribute("aria-pressed", "false");
      btn.setAttribute("aria-label", "Tap for sound");
      if (icon) icon.textContent = "🔊";
      if (lbl) lbl.textContent = "Tap for Sound";
    } else {
      btn.setAttribute("aria-pressed", "true");
      btn.setAttribute("aria-label", "Mute video sound");
      if (icon) icon.textContent = "🔊";
      if (lbl) lbl.textContent = "Sound On";
    }
  }
  function ensurePlaying(v) {
    if (!v || !v.paused) return;
    var p = v.play(); if (p && p.catch) p.catch(function () {});
  }
  /* Unmute synchronously (safe inside a user-gesture handler), then confirm playback continues. */
  function unmuteNow(v) {
    if (!v) return;
    setVideoMuted(v, false);
    var t = v.currentTime;
    var p = v.play();
    if (p && p.then) {
      p.then(function () {
        videoUnlocked = true;
        videoSoundBlocked = v.muted;
        updateVideoSoundUi();
      }).catch(function () {
        // Audible playback refused: keep the picture moving muted and keep asking for a tap.
        setVideoMuted(v, true);
        videoSoundBlocked = true;
        if (v.currentTime < t) { try { v.currentTime = t; } catch { /* ignore */ } }
        ensurePlaying(v);
        updateVideoSoundUi();
      });
    } else {
      videoSoundBlocked = v.muted;
      updateVideoSoundUi();
    }
  }
  function unlockFromGesture(e) {
    if (!videoSoundOn) return;
    var btn = $("bsa-video-sound");
    if (btn && e && e.target && e.target.nodeType === 1 && btn.contains(e.target)) return;
    var card = activeCard();
    var v = activeVideo();
    if (!v) return;
    if (!cardHasAudio(card)) { videoUnlocked = true; return; }
    if (videoUnlocked && !v.muted) return;
    unmuteNow(v);
  }
  ["click", "touchend", "keydown", "pointerup"].forEach(function (type) {
    document.addEventListener(type, unlockFromGesture, { capture: true, passive: true });
  });
  function playVideos(card) {
    var v = card && card.querySelector ? card.querySelector("video.bsa-video") : null;
    if (!v) { updateVideoSoundUi(); return; }
    v.loop = true; v.playsInline = true; v.volume = 1;
    var wantSound = videoSoundOn && cardHasAudio(card);
    if (!wantSound) {
      setVideoMuted(v, true);
      videoSoundBlocked = false;
      ensurePlaying(v);
      if (v.paused) { var pm = v.play(); if (pm && pm.catch) pm.catch(function () {}); }
      updateVideoSoundUi();
      return;
    }
    if (videoUnlocked) { unmuteNow(v); ensurePlaying(v); return; }
    // Try audible autoplay first (allowed when the visitor has engaged with the site before).
    setVideoMuted(v, false);
    var pr = v.play();
    if (pr && pr.then) {
      pr.then(function () {
        if (v.muted) { videoSoundBlocked = true; }
        else { videoUnlocked = true; videoSoundBlocked = false; }
        updateVideoSoundUi();
      }).catch(function () {
        setVideoMuted(v, true);
        videoSoundBlocked = true;
        updateVideoSoundUi();
        var fb = v.play(); if (fb && fb.catch) fb.catch(function () {});
      });
    } else {
      videoSoundBlocked = v.muted;
      updateVideoSoundUi();
    }
  }
  function seedAdHtml() {
    var c = adCard(VIDEO_ADS[0]);
    return c ? c.outerHTML : "";
  }
  function renderClicks() {
    var c = clicks();
    wrap.querySelectorAll("[data-clicks-for]").forEach(function (n) {
      var v = c[n.getAttribute("data-clicks-for")] || 0;
      n.textContent = v + (v === 1 ? " click" : " clicks");
    });
  }
  function liveText() { return (idx + 1) + "/" + pool.length; }
  function buildPool() {
    var winners = [];
    var pv = previewFromUrl();
    if (pv) winners.push(pv);
    myAds().forEach(function (m) { if (!pv || m.id !== pv.id) winners.push(m); });
    // v8: user-won ads first (slot #1), then the 3 real video ads.
    pool = winners.concat(videoAds()).filter(function (s) { return safeUrl(s.url); });
  }
  function currentRotateMs() {
    var s = pool[idx];
    var d = s && Number(s.durationMs);
    return d && d >= 3000 ? d : ROTATE_MS;
  }
  function restartProgress() {
    var bar = $("bsa-progress-bar");
    bar.style.animation = "none";
    void bar.offsetWidth;
    bar.style.animation = "";
    bar.style.animationDuration = (currentRotateMs() / 1000) + "s";
  }
  /* v16: the one advert for the current video/ad is a link in the top bar (between the logo and the menu). */
  function updateTopAd(slot) {
    var a = document.querySelector(".header [data-bs-top-ad]");
    if (!a || !slot) return;
    var url = slotProductUrl(slot) || safeUrl(slot.url || "");
    if (!url) { a.hidden = true; return; }
    var label = slot.productName || slot.brand || "";
    var dom = domainOf(url);
    try { var path = new URL(url).pathname.replace(/\/+$/, ""); if (path && path !== "/") dom += path; } catch { /* keep host */ }
    a.href = url;
    a.hidden = false;
    a.setAttribute("aria-label", "Visit " + label + " - featured product placement (" + dom + ")");
    a.setAttribute("data-slot-id", slot.id || "");
    var name = a.querySelector(".bs-top-ad-name"); if (name) name.textContent = label;
    var d = a.querySelector(".bs-top-ad-domain"); if (d) d.textContent = dom;
    fitTopAdName(name);
  }
  /* Shrink the product name just enough to stay on one line inside the top bar. */
  function fitTopAdName(name) {
    if (!name) return;
    name.style.fontSize = "";
    name.style.letterSpacing = "";
    var size = parseFloat(getComputedStyle(name).fontSize) || 11;
    var guard = 0;
    while (name.scrollWidth > name.clientWidth && size > 6.5 && guard < 24) {
      size -= 0.5; guard++;
      name.style.fontSize = size + "px";
    }
    if (name.scrollWidth > name.clientWidth) name.style.letterSpacing = "-0.04em";
  }
  window.addEventListener("resize", function () {
    fitTopAdName(document.querySelector(".bs-top-ad-name"));
  });
  function show(i, dir) {
    if (!pool.length) return;
    idx = ((i % pool.length) + pool.length) % pool.length;
    var slot = pool[idx];
    var card = adCard(slot);
    if (!card) return;
    currentId = slot.id;
    updateTopAd(slot);
    setMotionScene(slot);
    stage.classList.toggle("has-video", slot.kind === "video");
    spotStart = performance.now();
    var old = stage.querySelectorAll(".bsa-ad");
    card.classList.add(dir < 0 ? "in-prev" : "in-next");
    stage.insertBefore(card, stage.querySelector(".bsa-count-badge"));
    void card.offsetWidth;
    card.classList.remove("in-prev", "in-next");
    old.forEach(function (o) {
      o.querySelectorAll("video").forEach(function (ov) { try { ov.muted = true; ov.pause(); } catch { /* ignore */ } });
      o.classList.add(dir < 0 ? "out-prev" : "out-next");
      o.setAttribute("aria-hidden", "true"); o.tabIndex = -1; o.removeAttribute("data-testid");
      setTimeout(function () { o.remove(); }, 650);
    });
    playVideos(card);
    $("bsa-live").textContent = liveText();
    $("bsa-board").setAttribute("data-pool", String(pool.length));
    $("bsa-board").setAttribute("data-pool-ids", pool.map(function (x) { return x.id; }).join(","));
    renderClicks();
    restartProgress();
    startRotation();
  }
  function renderBoard(focusId) {
    buildPool();
    var target = 0;
    if (focusId) {
      for (var k = 0; k < pool.length; k++) if (pool[k].id === focusId) { target = k; break; }
      show(target, 1);
      return;
    }
    if (currentId) {
      for (var j = 0; j < pool.length; j++) if (pool[j].id === currentId) { target = j; break; }
    }
    idx = target;
    var shown = stage.querySelector(".bsa-ad[data-testid]");
    if (!shown || shown.getAttribute("data-slot-id") !== pool[target].id) show(target, 1);
    else {
      playVideos(shown);
      updateTopAd(pool[target]);
      $("bsa-live").textContent = liveText();
      $("bsa-board").setAttribute("data-pool", String(pool.length));
    $("bsa-board").setAttribute("data-pool-ids", pool.map(function (x) { return x.id; }).join(","));
      renderClicks();
    }
  }
  function paused() { return hoverPause || touchPause || document.hidden || Date.now() < holdUntil || !modal.hidden; }
  function tick() {
    if (paused()) { restartProgress(); startRotation(); return; }
    show(idx + 1, 1);
  }
  function startRotation() { clearTimeout(timer); timer = setTimeout(tick, currentRotateMs()); }
  $("bsa-next").addEventListener("click", function (e) { e.stopPropagation(); show(idx + 1, 1); });
  $("bsa-prev").addEventListener("click", function (e) { e.stopPropagation(); show(idx - 1, -1); });
  function onSoundButton(e) {
    e.preventDefault();
    e.stopPropagation();
    var card = activeCard();
    var v = activeVideo();
    if (!cardHasAudio(card)) return;
    if (videoSoundOn && v && (v.muted || videoSoundBlocked)) {
      videoSoundOn = true;            // "Tap for Sound": unlock audible playback
    } else {
      videoSoundOn = !videoSoundOn;   // normal Sound On <-> Sound Off toggle
    }
    lsSet("bs-video-sound", videoSoundOn);
    if (v) {
      if (videoSoundOn) unmuteNow(v);  // synchronous inside the tap: unlocks iOS Safari / Chrome audio
      else { setVideoMuted(v, true); videoSoundBlocked = false; ensurePlaying(v); }
    }
    updateVideoSoundUi();
  }
  $("bsa-video-sound").addEventListener("click", onSoundButton);
  $("bsa-video-sound").addEventListener("pointerdown", function (e) { e.stopPropagation(); });
  var boardEl = $("bsa-board");
  boardEl.addEventListener("mouseenter", function () { hoverPause = true; boardEl.classList.add("is-paused"); });
  boardEl.addEventListener("mouseleave", function () { hoverPause = false; boardEl.classList.remove("is-paused"); restartProgress(); });
  boardEl.addEventListener("focusin", function () { hoverPause = true; boardEl.classList.add("is-paused"); });
  boardEl.addEventListener("focusout", function () { hoverPause = false; boardEl.classList.remove("is-paused"); });
  boardEl.addEventListener("touchstart", function () { touchPause = true; boardEl.classList.add("is-paused"); }, { passive: true });
  boardEl.addEventListener("touchend", function () { setTimeout(function () { touchPause = false; boardEl.classList.remove("is-paused"); restartProgress(); }, 2500); }, { passive: true });
  // Seed click counting on the pre-rendered first ad (replaced on first transition).
  stage.querySelectorAll(".bsa-ad").forEach(function (seedEl) {
    seedEl.addEventListener("click", function () {
      var id = seedEl.getAttribute("data-slot-id");
      var cc = clicks(); cc[id] = (cc[id] || 0) + 1; lsSet("bs-wall-clicks", cc); renderClicks();
    });
  });
  renderBoard();
  // v10: the pre-rendered seed card is replaced by a live card so its <video> gets the sound engine.
  (function adoptSeed() {
    var seed = stage.querySelector(".bsa-ad[data-testid='billboard-ad']");
    if (seed && seed.classList.contains("is-video") && pool[idx] && pool[idx].kind === "video") {
      var live = adCard(pool[idx]);
      if (live) { seed.replaceWith(live); stage.classList.add("has-video"); playVideos(live); }
    } else if (seed) {
      playVideos(seed);
    }
    updateVideoSoundUi();
  })();
  startRotation();
  setInterval(updateCountdown, 200);
  fetch("/data/billboard-slots.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (d) {
    if (Array.isArray(d.videoRotation)) {
      var vids = d.videoRotation.filter(function (v) { return v && slotProductUrl(v) && safeAsset(v.video); });
      if (vids.length) VIDEO_ADS = vids;
    }
    renderBoard();
  }).catch(function () { renderBoard(); });

  /* ---------------- v4: 60fps canvas motion-video backdrop ---------------- */
  var pendingScene = null;
  var motion = { canvas: null, ctx: null, w: 0, h: 0, dpr: 1, theme: "tech", accent: "#4285F4", t0: 0, start: 0, frames: 0, raf: 0, reduce: false, visible: true, parts: [] };
  function themeFor(slot) {
    if (slot.kind === "winner") return "winner";
    var c = String(slot.category || "").toLowerCase();
    if (/fintech|crypto|pay|bank/.test(c)) return "fintech";
    if (/gam|hardware/.test(c)) return "grid";
    if (/apparel|fashion|lifestyle|sport/.test(c)) return "studio";
    if (/travel|auto|car/.test(c)) return "trails";
    if (/food|beverage|drink/.test(c)) return "bokeh";
    return "tech";
  }
  function hexRgb(h) { h = safeAccent(h).slice(1); return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)]; }
  function rgba(c, a) { return "rgba(" + c[0] + "," + c[1] + "," + c[2] + "," + a + ")"; }
  function lighten(c, k) { return c.map(function (v) { return Math.round(v + (255 - v) * k); }); }
  function motionSize() {
    var m = motion, r = stage.getBoundingClientRect();
    m.dpr = Math.min(2, window.devicePixelRatio || 1);
    m.w = Math.max(1, Math.round(r.width)); m.h = Math.max(1, Math.round(r.height));
    m.canvas.width = Math.round(m.w * m.dpr); m.canvas.height = Math.round(m.h * m.dpr);
  }
  function seedParts() {
    var p = [];
    for (var i = 0; i < 70; i++) p.push({ x: Math.random(), y: Math.random(), z: 0.3 + Math.random() * 0.7, s: Math.random() * Math.PI * 2, v: 0.3 + Math.random() * 0.9 });
    motion.parts = p;
  }
  function drawMotion(now) {
    var m = motion, ctx = m.ctx, W = m.w, H = m.h;
    var t = m.reduce ? 1.2 : (now - m.start) / 1000;
    var spot = m.reduce ? 1.5 : Math.min(9, (now - m.t0) / 1000);
    var A = hexRgb(m.accent), L = lighten(A, 0.55), D = A.map(function (v) { return Math.round(v * 0.18); });
    ctx.setTransform(m.dpr, 0, 0, m.dpr, 0, 0);
    var bg = ctx.createLinearGradient(0, 0, W, H);
    bg.addColorStop(0, rgba(D, 1)); bg.addColorStop(0.55, "#07040d"); bg.addColorStop(1, rgba(A.map(function (v) { return Math.round(v * 0.35); }), 1));
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H);
    var glow = ctx.createRadialGradient(W * (0.25 + 0.1 * Math.sin(t * 0.4)), H * 0.45, 0, W * 0.3, H * 0.5, Math.max(W, H) * 0.7);
    glow.addColorStop(0, rgba(A, 0.55)); glow.addColorStop(1, rgba(A, 0));
    ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = "lighter";
    var i, p, x, y;
    if (m.theme === "tech" || m.theme === "winner") {
      // neural-light particles + links + sweeping laser beams
      var pts = [];
      for (i = 0; i < 46; i++) {
        p = m.parts[i];
        x = ((p.x + t * 0.025 * p.v) % 1) * W; y = (p.y + 0.04 * Math.sin(t * p.v + p.s)) * H;
        pts.push([x, y, p.z]);
      }
      ctx.lineWidth = 1;
      for (i = 0; i < pts.length; i++) for (var j = i + 1; j < pts.length; j++) {
        var dx = pts[i][0] - pts[j][0], dy = pts[i][1] - pts[j][1], d2 = dx * dx + dy * dy;
        if (d2 < 110 * 110) { ctx.strokeStyle = rgba(L, 0.22 * (1 - Math.sqrt(d2) / 110)); ctx.beginPath(); ctx.moveTo(pts[i][0], pts[i][1]); ctx.lineTo(pts[j][0], pts[j][1]); ctx.stroke(); }
      }
      pts.forEach(function (q) { ctx.fillStyle = rgba(L, 0.55 + 0.4 * q[2]); ctx.beginPath(); ctx.arc(q[0], q[1], 1.2 + 2.2 * q[2], 0, 6.2832); ctx.fill(); });
      for (i = 0; i < 3; i++) {
        var bx = ((t * 0.22 + i / 3) % 1.3 - 0.15) * W;
        var lg = ctx.createLinearGradient(bx - 60, 0, bx + 60, 0);
        lg.addColorStop(0, rgba(A, 0)); lg.addColorStop(0.5, rgba(i === 1 ? [255, 255, 255] : L, 0.35)); lg.addColorStop(1, rgba(A, 0));
        ctx.save(); ctx.translate(bx, 0); ctx.transform(1, 0, -0.35, 1, 0, 0); ctx.fillStyle = lg; ctx.fillRect(-60, -20, 120, H + 40); ctx.restore();
      }
    } else if (m.theme === "fintech") {
      // holographic prism light-waves
      var hues = [A, [240, 43, 158], [201, 242, 58], L];
      for (i = 0; i < 7; i++) {
        ctx.beginPath();
        for (x = 0; x <= W; x += 8) {
          y = H * (0.25 + i * 0.08) + Math.sin(x * 0.008 + t * (0.8 + i * 0.12) + i) * H * 0.09 + Math.sin(x * 0.02 - t * 1.3) * 6;
          if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.strokeStyle = rgba(hues[i % hues.length], 0.28); ctx.lineWidth = 2 + (i % 3); ctx.stroke();
      }
      var px = ((t * 0.12) % 1.2 - 0.1) * W;
      var pg = ctx.createLinearGradient(px, 0, px + W * 0.25, H);
      pg.addColorStop(0, "rgba(255,80,200,0)"); pg.addColorStop(0.3, "rgba(120,220,255,0.18)"); pg.addColorStop(0.6, "rgba(201,242,58,0.16)"); pg.addColorStop(1, rgba(A, 0));
      ctx.fillStyle = pg; ctx.fillRect(px, 0, W * 0.25, H);
    } else if (m.theme === "grid") {
      // 3D perspective synth grid pulse
      var hz = H * 0.52, vx = W * 0.5;
      var pulse = 0.6 + 0.4 * Math.sin(t * 3.2);
      ctx.strokeStyle = rgba(L, 0.35 + 0.3 * pulse); ctx.lineWidth = 1.5;
      for (i = -14; i <= 14; i++) { ctx.beginPath(); ctx.moveTo(vx + i * W * 0.03, hz); ctx.lineTo(vx + i * W * 0.16, H); ctx.stroke(); }
      var off = (t * 0.6) % 1;
      for (i = 0; i < 12; i++) {
        var f = (i + off) / 12; var yy = hz + (H - hz) * f * f;
        ctx.strokeStyle = rgba(i % 2 ? [240, 43, 158] : L, 0.25 + 0.5 * f); ctx.beginPath(); ctx.moveTo(0, yy); ctx.lineTo(W, yy); ctx.stroke();
      }
      var sun = ctx.createRadialGradient(vx, hz, 0, vx, hz, H * 0.42);
      sun.addColorStop(0, rgba(L, 0.55 * pulse + 0.2)); sun.addColorStop(1, rgba(A, 0));
      ctx.fillStyle = sun; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = rgba(L, 0.8); ctx.beginPath(); ctx.moveTo(0, hz); ctx.lineTo(W, hz); ctx.stroke();
    } else if (m.theme === "studio") {
      // dramatic studio spotlight strobes + kinetic ribbons
      for (i = 0; i < 3; i++) {
        var sx = W * (0.2 + 0.3 * i) + Math.sin(t * 0.7 + i * 2) * W * 0.12;
        var strobe = 0.35 + 0.35 * Math.max(0, Math.sin(t * 5 + i * 1.7));
        ctx.save(); ctx.beginPath(); ctx.moveTo(sx, -10); ctx.lineTo(sx - W * 0.18, H + 10); ctx.lineTo(sx + W * 0.18, H + 10); ctx.closePath();
        var sg = ctx.createLinearGradient(0, 0, 0, H); sg.addColorStop(0, rgba(i === 1 ? [255, 255, 255] : L, strobe)); sg.addColorStop(1, rgba(A, 0));
        ctx.fillStyle = sg; ctx.fill(); ctx.restore();
      }
      for (i = 0; i < 4; i++) {
        ctx.beginPath();
        for (x = 0; x <= W; x += 10) { y = H * (0.3 + i * 0.15) + Math.sin(x * 0.006 + t * 1.6 + i * 1.3) * H * 0.14; if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y); }
        ctx.strokeStyle = rgba(i % 2 ? [255, 166, 43] : L, 0.45); ctx.lineWidth = 3 + i; ctx.stroke();
      }
    } else if (m.theme === "trails") {
      // high-speed horizon light-trails
      var hy = H * 0.58;
      for (i = 0; i < 34; i++) {
        p = m.parts[i];
        var prog = (p.x + t * 0.35 * p.v) % 1;
        var dir = p.y > 0.5 ? 1 : -1;
        x = W * 0.5 + dir * prog * prog * W * 0.7; y = hy + prog * prog * (H - hy) * (0.3 + p.y);
        var len = 10 + prog * prog * 120 * p.v;
        ctx.strokeStyle = rgba(i % 3 === 0 ? [255, 255, 255] : L, 0.25 + 0.6 * prog); ctx.lineWidth = 1 + prog * 3;
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - dir * len, y - prog * 6); ctx.stroke();
      }
      var hg = ctx.createLinearGradient(0, hy - 30, 0, hy + 30); hg.addColorStop(0, rgba(A, 0)); hg.addColorStop(0.5, rgba(L, 0.6)); hg.addColorStop(1, rgba(A, 0));
      ctx.fillStyle = hg; ctx.fillRect(0, hy - 30, W, 60);
    } else {
      // food & beverage: vibrant liquid-glow bokeh waves
      for (i = 0; i < 26; i++) {
        p = m.parts[i];
        x = ((p.x + t * 0.02 * p.v) % 1) * W; y = ((p.y - t * 0.05 * p.v) % 1 + 1) % 1 * H;
        var rr = 8 + p.z * 34;
        var bgl = ctx.createRadialGradient(x, y, 0, x, y, rr);
        bgl.addColorStop(0, rgba(i % 3 === 0 ? [255, 166, 43] : L, 0.45)); bgl.addColorStop(1, rgba(A, 0));
        ctx.fillStyle = bgl; ctx.beginPath(); ctx.arc(x, y, rr, 0, 6.2832); ctx.fill();
      }
      for (i = 0; i < 3; i++) {
        ctx.beginPath(); ctx.moveTo(0, H);
        for (x = 0; x <= W; x += 10) { y = H * (0.62 + i * 0.1) + Math.sin(x * 0.01 + t * (1 + i * 0.3) + i) * 16; ctx.lineTo(x, y); }
        ctx.lineTo(W, H); ctx.closePath(); ctx.fillStyle = rgba(i % 2 ? [240, 43, 158] : A, 0.22); ctx.fill();
      }
    }
    // specular light sweep across the frame once per spot
    if (!m.reduce && spot < 1.6) {
      var sw = (spot / 1.6) * (W * 1.4) - W * 0.2;
      ctx.save(); ctx.translate(sw, 0); ctx.transform(1, 0, -0.3, 1, 0, 0);
      var sg2 = ctx.createLinearGradient(-90, 0, 90, 0);
      sg2.addColorStop(0, "rgba(255,255,255,0)"); sg2.addColorStop(0.5, "rgba(255,255,255,0.38)"); sg2.addColorStop(1, "rgba(255,255,255,0)");
      ctx.fillStyle = sg2; ctx.fillRect(-90, -20, 180, H + 40); ctx.restore();
    }
    ctx.globalCompositeOperation = "source-over";
    // LED pixel grid sheen
    ctx.fillStyle = "rgba(0,0,0,0.10)";
    for (y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 1);
    m.frames++;
    m.canvas.setAttribute("data-frames", String(m.frames));
  }
  function motionLoop(now) {
    motion.raf = 0;
    if (!motion.visible || document.hidden) return;
    drawMotion(now);
    if (!motion.reduce) motion.raf = requestAnimationFrame(motionLoop);
  }
  function motionKick() { if (!motion.raf) motion.raf = requestAnimationFrame(motionLoop); }
  function setMotionScene(slot) {
    if (!motion || !motion.canvas) { pendingScene = slot; return; } // called before the canvas engine is initialised
    motion.theme = themeFor(slot); motion.accent = safeAccent(slot.accent); motion.t0 = performance.now();
    motion.canvas.setAttribute("data-theme", motion.theme);
    motionKick();
    if (motion.reduce) drawMotion(performance.now());
  }
  function initMotion() {
    var c = document.createElement("canvas");
    c.className = "bsa-motion"; c.id = "bsa-motion"; c.setAttribute("aria-hidden", "true"); c.setAttribute("data-testid", "motion-canvas");
    stage.insertBefore(c, stage.firstChild);
    motion.canvas = c; motion.ctx = c.getContext("2d");
    motion.reduce = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
    motion.start = performance.now(); motion.t0 = motion.start;
    seedParts(); motionSize();
    if (window.ResizeObserver) new ResizeObserver(function () { motionSize(); if (motion.reduce) drawMotion(performance.now()); }).observe(stage);
    else window.addEventListener("resize", motionSize);
    if (window.IntersectionObserver) new IntersectionObserver(function (es) { motion.visible = es[0].isIntersecting; if (motion.visible) motionKick(); }).observe(stage);
    document.addEventListener("visibilitychange", function () { if (!document.hidden) motionKick(); });
    setMotionScene(pendingScene || (pool[idx]) || SEED);
  }

  /* commercial countdown synced with the rotation progress bar */
  function updateCountdown() {
    var cd = $("bsa-countdown"); if (!cd) return;
    if (paused()) { return; }
    var left = Math.max(0, ROTATE_MS - (performance.now() - spotStart));
    cd.textContent = "0:0" + Math.min(5, Math.ceil(left / 1000));
  }
  /* ---------------- sound ---------------- */
  var actx = null;
  function tone(freq, dur, type, when, vol) {
    if (!soundOn) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      var t0 = actx.currentTime + (when || 0);
      var o = actx.createOscillator(), g = actx.createGain();
      o.type = type || "square"; o.frequency.setValueAtTime(freq, t0);
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(vol || 0.1, t0 + 0.008); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      o.connect(g); g.connect(actx.destination); o.start(t0); o.stop(t0 + dur + 0.02);
    } catch { /* audio unavailable */ }
  }
  function labels() {
    $("bsa-sound").innerHTML = '<span aria-hidden="true">' + (soundOn ? "🔊" : "🔇") + '</span> Sound<span class="bsa-chip-state">' + (soundOn ? ": On" : ": Off") + '</span>'; $("bsa-sound").setAttribute("aria-pressed", String(soundOn));
    $("bsa-turbo").innerHTML = '<span aria-hidden="true">⚡</span> Turbo<span class="bsa-chip-state">' + (turbo ? ": On" : ": Off") + '</span>'; $("bsa-turbo").setAttribute("aria-pressed", String(turbo));
  }
  labels();
  $("bsa-sound").addEventListener("click", function () { soundOn = !soundOn; lsSet("bs-spin-sound", soundOn); labels(); tone(660, 0.08); });
  $("bsa-turbo").addEventListener("click", function () { turbo = !turbo; lsSet("bs-arcade-turbo", turbo); labels(); });

  /* ---------------- HUD ---------------- */
  function renderHud() {
    $("bsa-spins").textContent = String(S.spins);
    $("bsa-wins").textContent = String(S.wins);
    $("bsa-streak").textContent = String(S.streak);
    $("bsa-banked-n").textContent = String(S.banked);
    $("bsa-bank-total").textContent = String(S.banked);
    var claim = $("bsa-claim-open");
    $("bsa-claim-n").textContent = S.banked > 0 ? " (" + S.banked + ")" : "";
    claim.classList.toggle("has-banked", S.banked > 0);
    claim.disabled = !(S.banked > 0);
    claim.setAttribute("aria-label", S.banked > 0 ? "Claim " + S.banked + " banked ad" + (S.banked > 1 ? "s" : "") : "Claim: no banked ads yet");
  }
  function flashBanked() {
    var pill = $("bsa-banked"); var plus = $("bsa-plus");
    pill.classList.remove("is-flash"); plus.classList.remove("is-on"); void pill.offsetWidth;
    pill.classList.add("is-flash"); plus.classList.add("is-on");
    clearTimeout(flashBanked.t); flashBanked.t = setTimeout(function () { pill.classList.remove("is-flash"); plus.classList.remove("is-on"); }, 1800);
  }
  function fitResult() { /* v14: keep every spin-result message on one slim line inside the SPIN button */
    var r = $("bsa-result"); if (!r || !r.parentNode || r.parentNode.id !== "bsa-spin") return;
    r.style.fontSize = "";
    var size = parseFloat(getComputedStyle(r).fontSize) || 9;
    for (var i = 0; i < 24 && r.scrollWidth > r.clientWidth && size > 5.5; i++) { size -= 0.25; r.style.fontSize = size + "px"; }
  }
  function result(msg, kind) { var r = $("bsa-result"); r.textContent = msg; r.classList.toggle("is-win", kind === "win"); r.classList.toggle("is-hot", kind === "hot"); fitResult(); }
  window.addEventListener("resize", fitResult);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitResult);

  initMotion();

  /* ---------------- spinning (unlimited) ---------------- */
  var spinning = false;
  var reels = wrap.querySelectorAll(".bsa-reel");
  function rand() {
    if (window.crypto && crypto.getRandomValues) { var a = new Uint32Array(1); crypto.getRandomValues(a); return a[0] / 4294967296; }
    return Math.random();
  }
  /* v6: 6 independent reels, 8 uniform symbols, 2 paylines (top row, bottom row).
     Jackpot = either row 3-of-a-kind: 1 - (63/64)^2 = 3.10% (~1-in-32). */
  var REEL_STRIP = SYMBOLS.slice(0, 8);
  function spinReel() { return REEL_STRIP[Math.floor(rand() * REEL_STRIP.length)]; }
  function rowMatch3(r) { return r[0] === r[1] && r[1] === r[2]; }
  function rowTwo(r) { return r[0] === r[1] || r[1] === r[2] || r[0] === r[2]; }
  function pickOutcome() {
    var o = [spinReel(), spinReel(), spinReel(), spinReel(), spinReel(), spinReel()];
    var top = o.slice(0, 3), bot = o.slice(3, 6);
    var winRows = [];
    if (rowMatch3(top)) winRows.push(0);
    if (rowMatch3(bot)) winRows.push(1);
    var anticRows = [];
    if (top[0] === top[1]) anticRows.push(0);
    if (bot[0] === bot[1]) anticRows.push(1);
    var nearMiss = (!rowMatch3(top) && rowTwo(top)) || (!rowMatch3(bot) && rowTwo(bot));
    var kind = winRows.length ? "jackpot" : nearMiss ? "hot" : "none";
    return { kind: kind, reels: o, winRows: winRows, anticRows: anticRows, anticipate: anticRows.length > 0, nearMiss: nearMiss };
  }
  function simulateOdds(n) {
    n = n || 2000; var jack = 0, antic = 0, two = 0;
    for (var i = 0; i < n; i++) { var o = pickOutcome(); if (o.kind === "jackpot") jack++; if (o.anticipate) antic++; if (o.nearMiss) two++; }
    return { spins: n, jackpots: jack, jackpotRate: jack / n, anticipation: antic, anticipationRate: antic / n, nearMiss: two, theoreticalJackpot: 1 - Math.pow(63 / 64, 2) };
  }
  window.BSArcadeOdds = { simulate: simulateOdds, symbols: REEL_STRIP.slice(), theoreticalJackpot: 1 - Math.pow(63 / 64, 2) };
  function clearReelStates() {
    var machine = $("bsa-machine");
    machine.classList.remove("is-jackpot", "is-anticipate", "win-row-0", "win-row-1");
    reels.forEach(function (r) { r.classList.remove("is-anticipate", "is-win"); });
  }
  function spin() {
    if (spinning) return;
    spinning = true;
    S.spins += 1; save(); renderHud();
    result("Spinning…");
    var machine = $("bsa-machine");
    clearReelStates();
    var outcome = pickOutcome();
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var base = reduce ? 150 : turbo ? 260 : 800;
    var step = reduce ? 80 : turbo ? 130 : 480;
    var extra = outcome.anticipate ? (reduce ? 200 : turbo ? 400 : 550) : 0;
    var col3Antic = function (i) { return (i === 2 && outcome.anticRows.indexOf(0) >= 0) || (i === 5 && outcome.anticRows.indexOf(1) >= 0); };
    var intervals = [], stopped = 0;
    reels.forEach(function (reel, i) {
      var col = i % 3;
      reel.classList.add("is-spinning"); reel.classList.remove("is-stop");
      var span = reel.firstChild;
      intervals[i] = setInterval(function () { span.textContent = REEL_STRIP[Math.floor(Math.random() * REEL_STRIP.length)]; if (!(col === 2 && reel.classList.contains("is-anticipate"))) tone(380 + col * 70 + (i > 2 ? 30 : 0), 0.025, "square", 0, 0.05); }, turbo ? 55 : 80);
      var stopAt = base + col * step + (col === 2 ? extra : 0);
      if (col === 2 && col3Antic(i)) {
        setTimeout(function () {
          reel.classList.add("is-anticipate"); machine.classList.add("is-anticipate");
          result("Column 3… hold on!", "hot");
          if (i === 2 || outcome.anticRows.indexOf(0) < 0) {
            var ticks = Math.max(3, Math.round(extra / 110));
            for (var k = 0; k < ticks; k++) tone(520 + k * (420 / ticks), 0.07, "square", k * (extra / 1000) / ticks, 0.08);
          }
        }, base + step);
      }
      setTimeout(function () {
        clearInterval(intervals[i]);
        reel.classList.remove("is-spinning"); reel.classList.add("is-stop");
        reel.classList.remove("is-anticipate");
        span.textContent = outcome.reels[i];
        tone(180, 0.08, "triangle", 0, 0.14);
        stopped += 1;
        if (stopped === reels.length) {
          machine.classList.remove("is-anticipate");
          finish(outcome);
        }
      }, stopAt);
    });
  }
  function finish(outcome) {
    spinning = false;
    if (outcome.kind === "jackpot") {
      S.wins += 1; S.streak += 1; S.best = Math.max(S.best, S.streak); S.banked += 1; save();
      var machine = $("bsa-machine");
      machine.classList.add("is-jackpot");
      outcome.winRows.forEach(function (row) {
        machine.classList.add("win-row-" + row);
        for (var c = 0; c < 3; c++) reels[row * 3 + c].classList.add("is-win");
      });
      result("JACKPOT! +1 BANKED · Banked: " + S.banked + " · Keep spinning!", "win");
      flashBanked();
      [523, 659, 784, 1046, 1318, 1568].forEach(function (f, i) { tone(f, 0.22, "triangle", i * 0.1, 0.15); });
      confetti(220);
    } else if (outcome.nearMiss) {
      S.streak = 0; save();
      result("SO CLOSE! 2/3 MATCH — SPIN AGAIN", "hot");
      var res = $("bsa-result"); res.classList.remove("is-nearmiss"); void res.offsetWidth; res.classList.add("is-nearmiss");
      tone(420, 0.12, "sawtooth"); tone(300, 0.18, "sawtooth", 0.12);
    } else if (outcome.kind === "hot") {
      result("Two matching symbols. Spin again!", "hot");
      tone(700, 0.1, "triangle");
    } else {
      S.streak = 0; save();
      result("No match. Spin again, unlimited 24/7!");
    }
    renderHud();
  }
  $("bsa-spin").addEventListener("click", spin);
  document.addEventListener("keydown", function (e) {
    if (e.code !== "Space" && e.key !== " ") return;
    var t = e.target, tag = t && t.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || tag === "BUTTON" || tag === "A" || (t && t.isContentEditable)) return;
    if (!modal.hidden) return;
    e.preventDefault();
    spin();
  });
  $("bsa-share").addEventListener("click", function () {
    var link = SITE + "/win-a-slot/";
    if (navigator.share) navigator.share({ title: "Spin to Win a Billboard Slot", text: "Spin unlimited for a chance to win a billboard slot on Billboard Slots.", url: link }).catch(function () {});
    else copy(link).then(function () { result("Arcade link copied."); }, function () { window.prompt("Copy the arcade link", link); });
  });

  /* ---------------- confetti ---------------- */
  function confetti(count) {
    var ctx = canvas.getContext("2d"); if (!ctx) return;
    canvas.hidden = false;
    var W = canvas.width = window.innerWidth, H = canvas.height = window.innerHeight;
    var colors = ["#8E2FE3", "#F02B9E", "#C9F23A", "#FFA62B", "#ffffff"];
    var parts = [];
    for (var i = 0; i < count; i++) parts.push({ x: W / 2 + (Math.random() - .5) * W * .5, y: H * .4, vx: (Math.random() - .5) * 16, vy: -Math.random() * 15 - 4, s: 5 + Math.random() * 8, c: colors[i % colors.length], r: Math.random() * Math.PI, vr: (Math.random() - .5) * .3 });
    var start = Date.now();
    (function frame() {
      ctx.clearRect(0, 0, W, H);
      parts.forEach(function (p) { p.vy += 0.35; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * .6); ctx.restore(); });
      if (Date.now() - start < 2600) requestAnimationFrame(frame); else { ctx.clearRect(0, 0, W, H); canvas.hidden = true; }
    })();
  }

  /* ---------------- modal ---------------- */
  var launchMode = "win"; // "win" consumes an unclaimed win; "redeem" consumes a banked credit
  var pendingImg = "";
  var accentKey = "";
  var lastAd = null;
  function setTab(which) {
    var launch = which === "launch";
    $("bsa-tab-launch").setAttribute("aria-selected", String(launch));
    $("bsa-tab-bank").setAttribute("aria-selected", String(!launch));
    $("bsa-pane-launch").hidden = !launch;
    $("bsa-pane-bank").hidden = launch;
  }
  function openModal(tab, _redeem) {
    launchMode = "redeem";
    modal.hidden = false;
    $("bsa-launch-form").hidden = false; $("bsa-launch-done").hidden = true;
    $("bsa-modal-h").innerHTML = 'YOUR <span class="g">BANKED ADS: ' + S.banked + '</span>';
    $("bsa-tab-bank").hidden = false;
    setTab(tab || "launch");
    refreshBankPane();
    renderHud();
  }
  function closeModal() { modal.hidden = true; }
  $("bsa-close").addEventListener("click", closeModal);
  $("bsa-keep").addEventListener("click", closeModal);
  $("bsa-bank-keep").addEventListener("click", closeModal);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !modal.hidden) closeModal(); });
  $("bsa-tab-launch").addEventListener("click", function () { setTab("launch"); });
  $("bsa-tab-bank").addEventListener("click", function () { setTab("bank"); });
  $("bsa-claim-open").addEventListener("click", function () {
    if (S.banked > 0) openModal("launch", true);
    else result("No banked ads yet. Hit a jackpot to bank one.", "hot");
  });
  $("bsa-banked").addEventListener("click", function () {
    if (S.banked > 0) openModal("launch", true);
    else if (S.unclaimed > 0) openModal("bank", false);
    else result("No banked ads yet. Hit a jackpot to win a billboard slot.", "hot");
  });

  /* image upload + compression */
  function compress(file) {
    return new Promise(function (resolve, reject) {
      if (!file || !/^image\/(png|jpeg|webp|svg\+xml)$/.test(file.type)) { reject(new Error("Please choose a PNG, JPG, WebP or SVG image.")); return; }
      var reader = new FileReader();
      reader.onerror = function () { reject(new Error("Could not read that image.")); };
      reader.onload = function () {
        var img = new Image();
        img.onerror = function () { reject(new Error("Could not load that image.")); };
        img.onload = function () {
          var w = img.naturalWidth || 320, h = img.naturalHeight || 320;
          var scale = Math.min(1, 320 / w, 320 / h);
          var cw = Math.max(1, Math.round(w * scale)), ch = Math.max(1, Math.round(h * scale));
          var c = document.createElement("canvas"); c.width = cw; c.height = ch;
          var ctx = c.getContext("2d");
          var png = file.type === "image/png" || file.type === "image/svg+xml";
          if (!png) { ctx.fillStyle = "#ffffff"; ctx.fillRect(0, 0, cw, ch); }
          ctx.drawImage(img, 0, 0, cw, ch);
          var out = png ? c.toDataURL("image/png") : c.toDataURL("image/jpeg", 0.85);
          if (out.length > 120000) {
            var c2 = document.createElement("canvas"); c2.width = cw; c2.height = ch;
            var x2 = c2.getContext("2d"); x2.fillStyle = "#ffffff"; x2.fillRect(0, 0, cw, ch); x2.drawImage(c, 0, 0);
            out = c2.toDataURL("image/jpeg", 0.8);
          }
          resolve(out);
        };
        img.src = reader.result;
      };
      reader.readAsDataURL(file);
    });
  }
  function handleFile(file) {
    compress(file).then(function (d) {
      pendingImg = d;
      var t = $("bsa-thumb"); t.src = d; t.hidden = false;
      $("bsa-drop-text").textContent = "Image ready · click to replace";
      $("bsa-c-err").textContent = "";
    }, function (err) { $("bsa-c-err").textContent = err.message; });
  }
  $("bsa-file").addEventListener("change", function (e) { if (e.target.files && e.target.files[0]) handleFile(e.target.files[0]); });
  var drop = $("bsa-drop");
  ["dragenter", "dragover"].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.add("is-over"); }); });
  ["dragleave", "drop"].forEach(function (ev) { drop.addEventListener(ev, function (e) { e.preventDefault(); drop.classList.remove("is-over"); }); });
  drop.addEventListener("drop", function (e) { var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]; if (f) handleFile(f); });

  $("bsa-swatches").addEventListener("click", function (e) {
    var b = e.target.closest(".bsa-swatch"); if (!b) return;
    accentKey = b.getAttribute("data-accent");
    $("bsa-swatches").querySelectorAll(".bsa-swatch").forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
  });

  function encodePreview(ad) {
    var s = JSON.stringify({ b: ad.brand, h: ad.tagline, u: ad.url, a: ad.accentKey });
    return btoa(unescape(encodeURIComponent(s))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function claimPacket(ad) {
    return { type: "billboard_slot_claim", source: SITE + (MODE === "home" ? "/" : "/win-a-slot/"), submittedAt: new Date().toISOString(),
      claim: { brand: ad.brand, headline: ad.tagline, url: ad.url, accent: ad.accentKey, hasImage: !!ad.img }, previewUrl: ad.previewUrl };
  }

  $("bsa-ad-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var brand = clean($("bsa-c-brand").value, 40), headline = clean($("bsa-c-headline").value, 55), url = safeUrl($("bsa-c-url").value);
    var err = "";
    if (S.banked <= 0) err = "No win or banked ad available. Spin to win a slot.";
    else if (!brand) err = "Enter your brand or project name.";
    else if (!headline) err = "Enter a short ad headline.";
    else if (!url) err = "Enter a full destination URL starting with https://";
    else if (!ACCENTS[accentKey]) err = "Choose an accent colour.";
    $("bsa-c-err").textContent = err;
    if (err) return;
    var ad = { id: "winner-" + Date.now(), kind: "winner", brand: brand, tagline: headline, url: url, accentKey: accentKey, accent: ACCENTS[accentKey], img: pendingImg, isNew: true };
    ad.previewUrl = SITE + "/win-a-slot/?preview=" + encodePreview(ad);
    var ads = myAds(); ads.unshift(ad);
    var stored = lsSet("bs-billboard-my-ads", ads.slice(0, 8));
    if (!stored) { ad.img = ""; lsSet("bs-billboard-my-ads", ads.slice(0, 8).map(function (x) { return Object.assign({}, x, { img: "" }); })); }
    if (launchMode === "redeem") S.banked = Math.max(0, S.banked - 1); else S.unclaimed = Math.max(0, S.unclaimed - 1);
    save(); renderHud();
    lastAd = ad;
    renderBoard(ad.id);
    var board = $("bsa-board"); holdUntil = Date.now() + 9000; board.classList.add("is-paused"); setTimeout(function () { board.classList.remove("is-paused"); ad.isNew = false; restartProgress(); }, 9000);
    board.scrollIntoView({ behavior: "smooth", block: "nearest" });
    $("bsa-launch-form").hidden = true; $("bsa-launch-done").hidden = false;
    $("bsa-postx").href = "https://x.com/intent/post?text=" + encodeURIComponent("I won a free slot on BillboardSlots.com! " + brand + ": " + headline) + "&url=" + encodeURIComponent(ad.previewUrl);
    $("bsa-mail").href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Billboard slot claim: " + brand) + "&body=" + encodeURIComponent(
      ["Billboard slot claim", "", "Brand / project: " + brand, "Headline: " + headline, "Destination URL: " + url, "Accent colour: " + accentKey, "Preview link: " + ad.previewUrl].join("\n"));
    confetti(140);
    postWebhook(claimPacket(ad)).then(function (ok) { if (ok) $("bsa-launch-status").textContent = "Claim received by Billboard Slots."; });
    // reset form for next win
    pendingImg = ""; $("bsa-thumb").hidden = true; $("bsa-file").value = "";
    $("bsa-drop-text").innerHTML = DROP_TEXT;
  });
  function lstatus(m) { $("bsa-launch-status").textContent = m; }
  $("bsa-preview").addEventListener("click", function () { if (lastAd) copy(lastAd.previewUrl).then(function () { lstatus("Preview link copied."); }, function () { window.prompt("Copy your preview link", lastAd.previewUrl); }); });
  $("bsa-json").addEventListener("click", function () { if (lastAd) { downloadJson("billboard-slots-claim.json", claimPacket(lastAd)); lstatus("JSON claim packet downloaded."); } });
  $("bsa-png").addEventListener("click", function () {
    if (!lastAd) return;
    var ad = lastAd;
    var c = document.createElement("canvas"); c.width = 1200; c.height = 630;
    var x = c.getContext("2d");
    var g = x.createLinearGradient(0, 0, 1200, 630); g.addColorStop(0, "#07040d"); g.addColorStop(.55, "#2a1050"); g.addColorStop(1, "#8E2FE3");
    x.fillStyle = g; x.fillRect(0, 0, 1200, 630);
    x.fillStyle = ad.accent; x.fillRect(0, 600, 1200, 30);
    x.fillStyle = "#C9F23A"; x.font = "700 30px Inter, sans-serif"; x.fillText("JACKPOT WINNER", 80, 120);
    x.fillStyle = "#ffffff"; x.font = "600 72px Fredoka, Inter, sans-serif"; x.fillText("I Won a Free Slot on", 80, 215); x.fillText("BillboardSlots.com!", 80, 295);
    x.fillStyle = "rgba(255,255,255,.10)"; x.fillRect(80, 345, 1040, 190);
    x.fillStyle = ad.accent; x.fillRect(80, 345, 10, 190);
    var tx = 120;
    var draw = function () {
      x.fillStyle = "#ffffff"; x.font = "600 46px Fredoka, Inter, sans-serif"; x.fillText(ad.brand.slice(0, 34), tx, 420);
      x.font = "400 30px Inter, sans-serif"; x.fillStyle = "#eadcf7"; x.fillText(ad.tagline.slice(0, 55), tx, 470);
      x.fillStyle = "#C9F23A"; x.font = "700 26px Inter, sans-serif"; x.fillText(domainOf(ad.url), tx, 512);
      x.fillStyle = "#ffffff"; x.font = "600 24px Inter, sans-serif"; x.fillText("billboardslots.com/win-a-slot/", 80, 578);
      c.toBlob(function (b) { var u = URL.createObjectURL(b); download("billboard-slots-winner-card.png", u); setTimeout(function () { URL.revokeObjectURL(u); }, 1500); lstatus("Winner card downloaded."); }, "image/png");
    };
    var img = safeImg(ad.img);
    if (img) { var im = new Image(); im.onload = function () { x.drawImage(im, 110, 375, 130, 130); tx = 270; draw(); }; im.onerror = draw; im.src = img; }
    else draw();
  });

  /* ---------------- bank ---------------- */
  function profile() { return lsGet("bs-arcade-profile", null); }
  function refreshBankPane() {
    var p = profile();
    $("bsa-reg-form").hidden = !!p;
    $("bsa-reg-known").hidden = !p;
    if (p) $("bsa-reg-known").textContent = "Registered as " + p.name + ". Your banked credits are saved to this registration.";
    $("bsa-bank-total").textContent = String(S.banked);
    $("bsa-bank-btn").disabled = !(S.banked > 0) || !!p;
    $("bsa-bank-btn").textContent = p ? "Banked Credits Registered" : "Save / Register Banked Credits";
    $("bsa-bank-status").textContent = S.banked > 0 ? "" : "No banked ads yet. Every jackpot is banked automatically.";
  }
  $("bsa-bank-btn").addEventListener("click", function () {
    if (!(S.banked > 0) || profile()) { refreshBankPane(); return; }
    var p = profile();
    if (!p) {
      var name = clean($("bsa-r-name").value, 40), email = String($("bsa-r-email").value || "").trim();
      var err = "";
      if (!name) err = "Enter your name or handle.";
      else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) err = "Enter a valid email address.";
      $("bsa-r-err").textContent = err;
      if (err) return;
      p = { name: name, email: email, registeredAt: new Date().toISOString() };
      lsSet("bs-arcade-profile", p);
    }
    refreshBankPane();
    $("bsa-bank-status").textContent = "Registered. Banked Ads saved: " + S.banked + ". Keep spinning to stack more!";
    confetti(80);
    postWebhook({ type: "banked_ad_credit_registration", source: SITE + "/win-a-slot/", submittedAt: new Date().toISOString(), profile: p, banked: S.banked });
  });
  $("bsa-receipt").addEventListener("click", function () {
    downloadJson("billboard-slots-credit-receipt.json", { type: "banked_ad_credit_receipt", issuedAt: new Date().toISOString(), profile: profile(), banked: S.banked, wins: S.wins, spins: S.spins });
    $("bsa-bank-status").textContent = "Credit receipt downloaded.";
  });

  renderHud();
})();
