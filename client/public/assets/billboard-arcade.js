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
  /* Custom glossy slot icons (inline SVG sprite) replace the plain emoji symbols. */
  var ICON_FOR = { "🎬": "clapper", "📣": "megaphone", "⭐": "star", "🚀": "rocket", "💎": "diamond", "🎯": "target", "🎰": "seven", "🍒": "cherries" };
  var ICON_SPRITE = "<svg xmlns=\"http://www.w3.org/2000/svg\" class=\"bsa-sprite\" aria-hidden=\"true\" focusable=\"false\" width=\"0\" height=\"0\" style=\"position:absolute;width:0;height:0;overflow:hidden\"><defs><linearGradient id=\"bsi-gold\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FFF6B0\"/><stop offset=\".35\" stop-color=\"#FFD23F\"/><stop offset=\".7\" stop-color=\"#F5A20A\"/><stop offset=\"1\" stop-color=\"#B8650A\"/></linearGradient><linearGradient id=\"bsi-goldrim\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FFF3A6\"/><stop offset=\".5\" stop-color=\"#E8A317\"/><stop offset=\"1\" stop-color=\"#8A4B05\"/></linearGradient><linearGradient id=\"bsi-red\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FF7A7A\"/><stop offset=\".45\" stop-color=\"#F0223A\"/><stop offset=\"1\" stop-color=\"#8E0A1E\"/></linearGradient><linearGradient id=\"bsi-cherry\" x1=\".2\" y1=\"0\" x2=\".8\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FF8C8C\"/><stop offset=\".3\" stop-color=\"#F5263C\"/><stop offset=\".75\" stop-color=\"#B80E26\"/><stop offset=\"1\" stop-color=\"#6E0514\"/></linearGradient><linearGradient id=\"bsi-pink\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FF8AD0\"/><stop offset=\".5\" stop-color=\"#F02B9E\"/><stop offset=\"1\" stop-color=\"#9A0F62\"/></linearGradient><linearGradient id=\"bsi-purple\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#C79BFF\"/><stop offset=\".5\" stop-color=\"#8E2FE3\"/><stop offset=\"1\" stop-color=\"#4E1289\"/></linearGradient><linearGradient id=\"bsi-silver\" x1=\"0\" y1=\"0\" x2=\"1\" y2=\"0\"><stop offset=\"0\" stop-color=\"#8E96A8\"/><stop offset=\".3\" stop-color=\"#FFFFFF\"/><stop offset=\".55\" stop-color=\"#E3E7EF\"/><stop offset=\"1\" stop-color=\"#7C8496\"/></linearGradient><linearGradient id=\"bsi-dark\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#4A4A5A\"/><stop offset=\".5\" stop-color=\"#1E1E2A\"/><stop offset=\"1\" stop-color=\"#0B0B12\"/></linearGradient><linearGradient id=\"bsi-blue\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#B8F4FF\"/><stop offset=\".4\" stop-color=\"#3FC8F5\"/><stop offset=\"1\" stop-color=\"#0E5FB8\"/></linearGradient><linearGradient id=\"bsi-flame\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#FFF27A\"/><stop offset=\".45\" stop-color=\"#FFA62B\"/><stop offset=\"1\" stop-color=\"#F02B3A\"/></linearGradient><linearGradient id=\"bsi-green\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#B9F26A\"/><stop offset=\"1\" stop-color=\"#3E8E12\"/></linearGradient><linearGradient id=\"bsi-lime\" x1=\"0\" y1=\"0\" x2=\"0\" y2=\"1\"><stop offset=\"0\" stop-color=\"#F3FFB8\"/><stop offset=\".5\" stop-color=\"#C9F23A\"/><stop offset=\"1\" stop-color=\"#7FA80E\"/></linearGradient><radialGradient id=\"bsi-gloss\" cx=\".35\" cy=\".25\" r=\".6\"><stop offset=\"0\" stop-color=\"#fff\" stop-opacity=\".95\"/><stop offset=\"1\" stop-color=\"#fff\" stop-opacity=\"0\"/></radialGradient></defs><symbol id=\"bsi-clapper\" viewBox=\"0 0 64 64\"><rect x=\"6\" y=\"24\" width=\"52\" height=\"34\" rx=\"5\" fill=\"url(#bsi-dark)\" stroke=\"#05050A\" stroke-width=\"1.5\"/><rect x=\"11\" y=\"34\" width=\"42\" height=\"3\" rx=\"1.5\" fill=\"#fff\" opacity=\".85\"/><rect x=\"11\" y=\"41\" width=\"30\" height=\"3\" rx=\"1.5\" fill=\"#fff\" opacity=\".6\"/><rect x=\"11\" y=\"48\" width=\"36\" height=\"3\" rx=\"1.5\" fill=\"#fff\" opacity=\".4\"/><g transform=\"rotate(-12 6 24)\"><rect x=\"5\" y=\"12\" width=\"54\" height=\"12\" rx=\"3\" fill=\"url(#bsi-dark)\" stroke=\"#05050A\" stroke-width=\"1.5\"/><path d=\"M12 12h7l-5 12h-7zM26 12h7l-5 12h-7zM40 12h7l-5 12h-7zM54 12h5v12h-7z\" fill=\"#fff\"/></g><rect x=\"8\" y=\"26\" width=\"48\" height=\"4\" rx=\"2\" fill=\"#fff\" opacity=\".18\"/><circle cx=\"52\" cy=\"52\" r=\"3\" fill=\"url(#bsi-gold)\"/></symbol><symbol id=\"bsi-megaphone\" viewBox=\"0 0 64 64\"><path d=\"M14 24 46 10v44L14 40z\" fill=\"url(#bsi-pink)\" stroke=\"#6E0A46\" stroke-width=\"1.5\" stroke-linejoin=\"round\"/><path d=\"M18 25 42 15v6L18 30z\" fill=\"#fff\" opacity=\".35\"/><ellipse cx=\"46\" cy=\"32\" rx=\"5\" ry=\"22\" fill=\"url(#bsi-gold)\" stroke=\"#8A4B05\" stroke-width=\"1.5\"/><ellipse cx=\"46\" cy=\"32\" rx=\"2.2\" ry=\"16\" fill=\"#7A3E06\" opacity=\".55\"/><rect x=\"6\" y=\"24\" width=\"9\" height=\"16\" rx=\"3\" fill=\"url(#bsi-purple)\" stroke=\"#3A0C68\" stroke-width=\"1.5\"/><path d=\"M20 41l4 14h8l-3-12z\" fill=\"url(#bsi-dark)\" stroke=\"#05050A\" stroke-width=\"1.2\" stroke-linejoin=\"round\"/><path d=\"M54 22l6-4M55 32h7M54 42l6 4\" stroke=\"#FFD23F\" stroke-width=\"3\" stroke-linecap=\"round\"/></symbol><symbol id=\"bsi-star\" viewBox=\"0 0 64 64\"><path d=\"M32 4l8.2 17.3 19 2.4-14 13.1 3.6 18.8L32 46.3 15.2 55.6l3.6-18.8-14-13.1 19-2.4z\" fill=\"url(#bsi-goldrim)\" stroke=\"#7A4204\" stroke-width=\"1.6\" stroke-linejoin=\"round\"/><path d=\"M32 9.5l6.6 14 15.3 1.9-11.3 10.6 2.9 15.2L32 43.6l-13.5 7.6 2.9-15.2L10.1 25.4l15.3-1.9z\" fill=\"url(#bsi-gold)\"/><path d=\"M32 9.5l6.6 14-6.6 4.5-6.6-4.5z\" fill=\"#FFFBE0\" opacity=\".55\"/><path d=\"M32 28l-6.6-4.5-15.3 1.9z\" fill=\"#fff\" opacity=\".25\"/><path d=\"M50 8l1.6 3.6 3.6 1.6-3.6 1.6L50 18.4l-1.6-3.6-3.6-1.6 3.6-1.6z\" fill=\"#fff\"/></symbol><symbol id=\"bsi-rocket\" viewBox=\"0 0 64 64\"><path d=\"M25 44c-3 6-1 12 7 18 8-6 10-12 7-18z\" fill=\"url(#bsi-flame)\" stroke=\"#B8320A\" stroke-width=\"1\"/><path d=\"M29 45c-1 4 0 7 3 10 3-3 4-6 3-10z\" fill=\"#FFF7B0\"/><path d=\"M22 36 12 46l2 6 10-6zM42 36l10 10-2 6-10-6z\" fill=\"url(#bsi-red)\" stroke=\"#6E0514\" stroke-width=\"1.2\" stroke-linejoin=\"round\"/><path d=\"M32 2c9 7 13 18 12 32l-4 8H24l-4-8C19 20 23 9 32 2z\" fill=\"url(#bsi-silver)\" stroke=\"#4C5366\" stroke-width=\"1.5\" stroke-linejoin=\"round\"/><path d=\"M32 2c4 3 7 7 9 12H23c2-5 5-9 9-12z\" fill=\"url(#bsi-red)\" stroke=\"#6E0514\" stroke-width=\"1.2\" stroke-linejoin=\"round\"/><circle cx=\"32\" cy=\"24\" r=\"6.5\" fill=\"url(#bsi-goldrim)\"/><circle cx=\"32\" cy=\"24\" r=\"4.3\" fill=\"url(#bsi-blue)\"/><circle cx=\"30.5\" cy=\"22.5\" r=\"1.5\" fill=\"#fff\" opacity=\".9\"/><rect x=\"22\" y=\"38\" width=\"20\" height=\"4\" rx=\"1.5\" fill=\"url(#bsi-red)\"/></symbol><symbol id=\"bsi-diamond\" viewBox=\"0 0 64 64\"><path d=\"M18 8h28l14 16-28 34L4 24z\" fill=\"url(#bsi-blue)\" stroke=\"#083E80\" stroke-width=\"1.5\" stroke-linejoin=\"round\"/><path d=\"M18 8h28l-6 16H24z\" fill=\"#D8FAFF\" opacity=\".85\"/><path d=\"M4 24h20l8 34z\" fill=\"#1E86D8\" opacity=\".75\"/><path d=\"M60 24H40l-8 34z\" fill=\"#0B4F9E\" opacity=\".7\"/><path d=\"M24 24h16l-8 34z\" fill=\"#6FE0FF\" opacity=\".8\"/><path d=\"M18 8 4 24h20zM46 8l14 16H40z\" fill=\"#9DEEFF\" opacity=\".6\"/><path d=\"M4 24h56\" stroke=\"#fff\" stroke-width=\"1.2\" opacity=\".8\"/><path d=\"M18 8l6 16M46 8l-6 16M24 24l8 34M40 24l-8 34\" stroke=\"#fff\" stroke-width=\".9\" opacity=\".55\" fill=\"none\"/><path d=\"M52 4l1.4 3.2 3.2 1.4-3.2 1.4L52 13.2l-1.4-3.2-3.2-1.4 3.2-1.4z\" fill=\"#fff\"/></symbol><symbol id=\"bsi-target\" viewBox=\"0 0 64 64\"><circle cx=\"30\" cy=\"34\" r=\"27\" fill=\"url(#bsi-goldrim)\"/><circle cx=\"30\" cy=\"34\" r=\"24\" fill=\"#fff\" stroke=\"#8E0A1E\" stroke-width=\"1\"/><circle cx=\"30\" cy=\"34\" r=\"18\" fill=\"url(#bsi-red)\"/><circle cx=\"30\" cy=\"34\" r=\"12\" fill=\"#fff\"/><circle cx=\"30\" cy=\"34\" r=\"6.5\" fill=\"url(#bsi-red)\"/><path d=\"M10 16a26 26 0 0 1 22-9\" stroke=\"#fff\" stroke-width=\"2.5\" stroke-linecap=\"round\" fill=\"none\" opacity=\".55\"/><path d=\"M30 34 54 10\" stroke=\"#2A2A38\" stroke-width=\"3\" stroke-linecap=\"round\"/><path d=\"M54 10l6-6M54 10l-1-7M54 10l7 1\" stroke=\"url(#bsi-lime)\" stroke-width=\"3\" stroke-linecap=\"round\"/><circle cx=\"30\" cy=\"34\" r=\"2.2\" fill=\"#fff\"/></symbol><symbol id=\"bsi-seven\" viewBox=\"0 0 64 64\"><path d=\"M10 8h44v12L36 58H18l18-36H22v6H10z\" fill=\"#7A0A1C\" transform=\"translate(1.5 2)\"/><path d=\"M10 8h44v12L36 58H18l18-36H22v6H10z\" fill=\"url(#bsi-red)\" stroke=\"#FFF1A8\" stroke-width=\"2.2\" stroke-linejoin=\"round\"/><path d=\"M14 11h36v4H14z\" fill=\"#fff\" opacity=\".45\"/><path d=\"M50 4l1.4 3.2 3.2 1.4-3.2 1.4L50 13.2l-1.4-3.2-3.2-1.4 3.2-1.4z\" fill=\"#fff\"/></symbol><symbol id=\"bsi-cherries\" viewBox=\"0 0 64 64\"><path d=\"M22 40C24 26 32 14 46 8\" stroke=\"#3E6B12\" stroke-width=\"3\" stroke-linecap=\"round\" fill=\"none\"/><path d=\"M44 42C44 28 44 18 46 8\" stroke=\"#3E6B12\" stroke-width=\"3\" stroke-linecap=\"round\" fill=\"none\"/><path d=\"M44 8c6-5 14-4 17 1-5 5-13 5-17-1z\" fill=\"url(#bsi-green)\" stroke=\"#2C6409\" stroke-width=\"1\"/><circle cx=\"20\" cy=\"46\" r=\"14\" fill=\"url(#bsi-cherry)\" stroke=\"#5A0410\" stroke-width=\"1.3\"/><circle cx=\"44\" cy=\"48\" r=\"13\" fill=\"url(#bsi-cherry)\" stroke=\"#5A0410\" stroke-width=\"1.3\"/><ellipse cx=\"15\" cy=\"41\" rx=\"4.5\" ry=\"3\" transform=\"rotate(-35 15 41)\" fill=\"#fff\" opacity=\".8\"/><ellipse cx=\"39.5\" cy=\"43.5\" rx=\"4\" ry=\"2.6\" transform=\"rotate(-35 39.5 43.5)\" fill=\"#fff\" opacity=\".75\"/></symbol></svg>";
  function iconHtml(sym) { var n = ICON_FOR[sym] || "star"; return '<svg class="bsa-ico bsa-ico-' + n + '" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-' + n + '"/></svg>'; }
  function setReelSymbol(span, sym) { if (!span) return; span.setAttribute("data-sym", sym); span.innerHTML = iconHtml(sym); }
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
  /* Points live in their own key so spins, wins, streak, banked and claim counts are never rewritten by scoring.
     Score is for the longest matching run in that spin only, never a sum of runs:
     3 in a row = 1 point, 4 in a row = 2 points, 5 in a row = 3 points, jackpot (all 6 matching) = 10 points.
     Missing total starts at 0; old wins are not converted. */
  var POINTS_KEY = "bs-arcade-points";
  function readPoints() {
    var v = lsGet(POINTS_KEY, null);
    if (typeof v === "number" && isFinite(v) && v >= 0) return Math.floor(v);
    return 0;
  }
  var points = readPoints();
  function addPoints(n) {
    points = readPoints() + n;
    lsSet(POINTS_KEY, points);
    return points;
  }
  function pointsFor(outcome) {
    if (!outcome) return 0;
    if (outcome.kind === "jackpot") return 10;
    if (outcome.kind !== "win") return 0;
    var run = Number(outcome.bestRun) || 0;
    if (run >= 5) return 3;
    if (run >= 4) return 2;
    return 1;
  }
  var turbo = lsGet("bs-arcade-turbo", false) === true;
  var DROP_TEXT = "<b>Upload ad image, logo or video (Optional)</b><br />Optional — skip to auto-use a sleek stock billboard creative<br />PNG, JPG, WebP or SVG · MP4, M4V, WebM or MOV video";
  var soundOn = lsGet("bs-spin-sound", false) === true;

  /* v9: data-driven product-placement video catalog (viral launch video first; user-won ads insert in front).
   * Adding any future video with { id, kind: "video", brand, productName, productUrl/url, video, poster, hasAudio, durationMs }
   * (add burnedInPlacement: true when the video file already shows its own product placement badge)
   * automatically inherits synced sound autoplay and click-anywhere product linking. */
  // Newest videos go at the front of the queue by default, so the newest set plays first (before the JSON loads too).
  var VIDEO_ADS = [
    {"id": "humanoid-engineai-dance", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "EngineAI humanoid robots dancing in perfect sync · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/humanoid-engineai-dance.mp4", "poster": "/assets/ads/humanoid-engineai-dance.jpg", "hasAudio": true, "durationMs": 40000, "accent": "#00A3E0", "portrait": true, "newestSet": true},
    {"id": "humanoid-t800-launch", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "EngineAI T800 full-size humanoid robot launch · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/humanoid-t800-launch.mp4", "poster": "/assets/ads/humanoid-t800-launch.jpg", "hasAudio": true, "durationMs": 30000, "accent": "#F5F5F7", "portrait": true, "newestSet": true},
    {"id": "humanoid-robot-football", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Humanoid robots battling for the ball at football training · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/humanoid-robot-football.mp4", "poster": "/assets/ads/humanoid-robot-football.jpg", "hasAudio": true, "durationMs": 19000, "accent": "#000000", "portrait": true, "newestSet": true},
    {"id": "humanoid-robocup", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Humanoid robot football team training for RoboCup · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/humanoid-robocup.mp4", "poster": "/assets/ads/humanoid-robocup.jpg", "hasAudio": true, "durationMs": 28000, "accent": "#FFD600", "portrait": true, "newestSet": true},
    {"id": "humanoid-7s-store", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Humanoid robots perform at China’s first humanoid robot store · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/humanoid-7s-store.mp4", "poster": "/assets/ads/humanoid-7s-store.jpg", "hasAudio": true, "durationMs": 30000, "accent": "#D4AF69", "portrait": true, "newestSet": true},
    {"id": "humanoid-4s-store", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Humanoid robots serving at the world’s first embodied AI robot store · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/humanoid-4s-store.mp4", "poster": "/assets/ads/humanoid-4s-store.jpg", "hasAudio": true, "durationMs": 30000, "accent": "#00A3E0", "portrait": true, "newestSet": true},
    {"id": "humanoid-traffic-985", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "AI traffic police robot directing cars in Hangzhou · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/humanoid-traffic-985.mp4", "poster": "/assets/ads/humanoid-traffic-985.jpg", "hasAudio": true, "durationMs": 30000, "accent": "#F5F5F7", "portrait": true, "newestSet": true},
    {"id": "bolivia-humanoid", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Humanoid robots at Robotics Creators Bolivia · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/bolivia-humanoid.mp4", "poster": "/assets/ads/bolivia-humanoid.jpg", "hasAudio": true, "durationMs": 61489, "accent": "#00A3E0", "portrait": true},
    {"id": "ipex-line", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "NASA IPEX autonomous rover driving a line · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/ipex-line.mp4", "poster": "/assets/ads/ipex-line.jpg", "hasAudio": true, "durationMs": 10943, "accent": "#F5F5F7", "portrait": true},
    {"id": "hannah-fry-ai", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Hannah Fry asks if AI is better at maths than people · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/hannah-fry-ai.mp4", "poster": "/assets/ads/hannah-fry-ai.jpg", "hasAudio": true, "durationMs": 87209, "accent": "#000000", "portrait": true},
    {"id": "bolivia-terminator", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Terminator T-800 humanoid replica at the Bolivia robot museum · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/bolivia-terminator.mp4", "poster": "/assets/ads/bolivia-terminator.jpg", "hasAudio": true, "durationMs": 8607, "accent": "#FFD600", "portrait": true},
    {"id": "smet", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Small Multipurpose Equipment Transport unmanned vehicle · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/smet.mp4", "poster": "/assets/ads/smet.jpg", "hasAudio": true, "durationMs": 44067, "accent": "#D4AF69", "portrait": true},
    {"id": "chatgpt-deepseek", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Comparing ChatGPT and DeepSeek · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/chatgpt-deepseek.mp4", "poster": "/assets/ads/chatgpt-deepseek.jpg", "hasAudio": true, "durationMs": 71667, "accent": "#00A3E0", "portrait": true},
    {"id": "usv-philippines", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Soldiers launch unmanned surface vessels in the Philippines · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/usv-philippines.mp4", "poster": "/assets/ads/usv-philippines.jpg", "hasAudio": true, "durationMs": 17800, "accent": "#F5F5F7", "portrait": true},
    {"id": "wiki-ai", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Wikipedia in the age of AI · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/wiki-ai.mp4", "poster": "/assets/ads/wiki-ai.jpg", "hasAudio": true, "durationMs": 61673, "accent": "#000000", "portrait": true},
    {"id": "new-tech-10mtn", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Ghost X reconnaissance drone demonstration · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/new-tech-10mtn.mp4", "poster": "/assets/ads/new-tech-10mtn.jpg", "hasAudio": true, "durationMs": 60033, "accent": "#FFD600", "portrait": true},
    {"id": "ai-pintar", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Does AI make people smarter or less sharp · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/ai-pintar.mp4", "poster": "/assets/ads/ai-pintar.jpg", "hasAudio": true, "durationMs": 85625, "accent": "#D4AF69", "portrait": true},
    {"id": "lion-parade", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Lion parade of the faux lions · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/lion-parade.mp4", "poster": "/assets/ads/lion-parade.jpg", "hasAudio": true, "durationMs": 18071, "accent": "#00A3E0", "portrait": true},
    {"id": "fire-theyyam", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Fire Theyyam ritual at night · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/fire-theyyam.mp4", "poster": "/assets/ads/fire-theyyam.jpg", "hasAudio": true, "durationMs": 81000, "accent": "#F5F5F7", "portrait": true},
    {"id": "cdmx-worldcup-fans", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Mexico fans celebrating at the Angel, Mexico City · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/cdmx-worldcup-fans.mp4", "poster": "/assets/ads/cdmx-worldcup-fans.jpg", "hasAudio": true, "durationMs": 13967, "accent": "#000000", "portrait": true},
    {"id": "raibeshe-dance", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Raibeshe folk martial dance at Poush Utsav · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/raibeshe-dance.mp4", "poster": "/assets/ads/raibeshe-dance.jpg", "hasAudio": true, "durationMs": 19933, "accent": "#FFD600", "portrait": true},
    {"id": "fruit-carts", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "A man and a child moving carts of fruit · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/fruit-carts.mp4", "poster": "/assets/ads/fruit-carts.jpg", "hasAudio": true, "durationMs": 14567, "accent": "#D4AF69", "portrait": true},
    {"id": "assumption-dances", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Traditional dances at the Assumption celebration · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/assumption-dances.mp4", "poster": "/assets/ads/assumption-dances.jpg", "hasAudio": true, "durationMs": 10968, "accent": "#00A3E0", "portrait": true},
    {"id": "iyase-arrival", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Arrival of the Iyase of Issele Uku · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/iyase-arrival.mp4", "poster": "/assets/ads/iyase-arrival.jpg", "hasAudio": true, "durationMs": 16067, "accent": "#F5F5F7", "portrait": true},
    {"id": "king-returns", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "The King returns after his ritual at the market square · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/king-returns.mp4", "poster": "/assets/ads/king-returns.jpg", "hasAudio": true, "durationMs": 12867, "accent": "#000000", "portrait": true},
    {"id": "palace-drummers", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Palace drummers performing for the Queen mother · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/palace-drummers.mp4", "poster": "/assets/ads/palace-drummers.jpg", "hasAudio": true, "durationMs": 10682, "accent": "#FFD600", "portrait": true},
    {"id": "ledge-geyser", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Ledge Geyser erupting, Yellowstone · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/ledge-geyser.mp4", "poster": "/assets/ads/ledge-geyser.jpg", "hasAudio": true, "durationMs": 36822, "accent": "#D4AF69", "portrait": true},
    {"id": "tightrope-walking", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Traditional tightrope walking · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/tightrope-walking.mp4", "poster": "/assets/ads/tightrope-walking.jpg", "hasAudio": true, "durationMs": 58733, "accent": "#00A3E0", "portrait": true},
    {"id": "banderilla-horses", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Horse riders at the end of the 16 September parade in Banderilla · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/banderilla-horses.mp4", "poster": "/assets/ads/banderilla-horses.jpg", "hasAudio": true, "durationMs": 47188, "accent": "#F5F5F7", "portrait": true},
    {"id": "karakol-ski-flag", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Skiing in a national Kyrgyz costume with the Kyrgyz flag, Karakol · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/karakol-ski-flag.mp4", "poster": "/assets/ads/karakol-ski-flag.jpg", "hasAudio": true, "durationMs": 27269, "accent": "#000000", "portrait": true},
    {"id": "carnival-alto-tio-diego", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Carnival opening in Alto Tío Diego · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/carnival-alto-tio-diego.mp4", "poster": "/assets/ads/carnival-alto-tio-diego.jpg", "hasAudio": true, "durationMs": 25093, "accent": "#FFD600", "portrait": true},
    {"id": "fandango-bamba", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Fandango in Xalapa, dancing La Bamba · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/fandango-bamba.mp4", "poster": "/assets/ads/fandango-bamba.jpg", "hasAudio": true, "durationMs": 42219, "accent": "#D4AF69", "portrait": true},
    {"id": "maracatu-pirenopolis", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Maracatu carnival parade in Pirenópolis · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/maracatu-pirenopolis.mp4", "poster": "/assets/ads/maracatu-pirenopolis.jpg", "hasAudio": true, "durationMs": 41607, "accent": "#00A3E0", "portrait": true},
    {"id": "myrtle-falls", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Myrtle Falls, Mount Rainier National Park · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/myrtle-falls.mp4", "poster": "/assets/ads/myrtle-falls.jpg", "hasAudio": true, "durationMs": 20416, "accent": "#F5F5F7", "portrait": true},
    {"id": "austria-waterfall", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Waterfall in Austria · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/austria-waterfall.mp4", "poster": "/assets/ads/austria-waterfall.jpg", "hasAudio": true, "durationMs": 12933, "accent": "#000000", "portrait": true},
    {"id": "trio-huastecos", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Huasteco trio singing verses · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/trio-huastecos.mp4", "poster": "/assets/ads/trio-huastecos.jpg", "hasAudio": true, "durationMs": 37403, "accent": "#FFD600", "portrait": true},
    {"id": "obi-ine-aho", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "The Obi held back at the Ine Aho festival · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/obi-ine-aho.mp4", "poster": "/assets/ads/obi-ine-aho.jpg", "hasAudio": true, "durationMs": 8871, "accent": "#D4AF69", "portrait": true},
    {"id": "giant-panda-bamboo", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Giant panda eating bamboo · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/giant-panda-bamboo.mp4", "poster": "/assets/ads/giant-panda-bamboo.jpg", "hasAudio": true, "durationMs": 43370, "accent": "#00A3E0", "portrait": true},
    {"id": "moon-jellyfish", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Moon jellyfish at the National Aquarium · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/moon-jellyfish.mp4", "poster": "/assets/ads/moon-jellyfish.jpg", "hasAudio": true, "durationMs": 18067, "accent": "#F5F5F7", "portrait": true},
    {"id": "lavash-tonir", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "Baking lavash in a tonir oven, Armenia · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/lavash-tonir.mp4", "poster": "/assets/ads/lavash-tonir.jpg", "hasAudio": true, "durationMs": 60099, "accent": "#000000", "portrait": true},
    {"id": "fufu-pounding", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Pounding fufu in northern Ghana · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/fufu-pounding.mp4", "poster": "/assets/ads/fufu-pounding.jpg", "hasAudio": true, "durationMs": 11040, "accent": "#FFD600", "portrait": true},
    {"id": "holika-bonfire", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Holika Dahan bonfire on Holi eve, Delhi · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/holika-bonfire.mp4", "poster": "/assets/ads/holika-bonfire.jpg", "hasAudio": true, "durationMs": 11484, "accent": "#D4AF69", "portrait": true},
    {"id": "handicraft-horse", "kind": "video", "brand": "adidas", "productName": "adidas Originals", "tagline": "An old craftsman making a horse statue · adidas Originals", "category": "Apparel", "url": "https://www.adidas.com/", "productUrl": "https://www.adidas.com/", "video": "/assets/ads/handicraft-horse.mp4", "poster": "/assets/ads/handicraft-horse.jpg", "hasAudio": true, "durationMs": 42000, "accent": "#000000", "portrait": true},
    {"id": "liliputbahn-steam", "kind": "video", "brand": "GoPro", "productName": "GoPro HERO Action Cameras", "tagline": "Steam locomotive of the Liliputbahn, Vienna Prater · GoPro HERO Action Cameras", "category": "Cameras", "url": "https://gopro.com/", "productUrl": "https://gopro.com/", "video": "/assets/ads/liliputbahn-steam.mp4", "poster": "/assets/ads/liliputbahn-steam.jpg", "hasAudio": true, "durationMs": 60982, "accent": "#00A3E0", "portrait": true},
    {"id": "capitol-corridor-river", "kind": "video", "brand": "Apple", "productName": "Apple iPhone", "tagline": "Capitol Corridor train and a boat on the Sacramento River · Apple iPhone", "category": "Phones", "url": "https://www.apple.com/iphone/", "productUrl": "https://www.apple.com/iphone/", "video": "/assets/ads/capitol-corridor-river.mp4", "poster": "/assets/ads/capitol-corridor-river.jpg", "hasAudio": true, "durationMs": 26720, "accent": "#F5F5F7", "portrait": true},
    {"id": "eurostar-brussels", "kind": "video", "brand": "Nikon", "productName": "Nikon Z Series Mirrorless", "tagline": "Eurostar arriving at Bruxelles-Midi · Nikon Z Series Mirrorless", "category": "Cameras", "url": "https://www.nikon.com/", "productUrl": "https://www.nikon.com/", "video": "/assets/ads/eurostar-brussels.mp4", "poster": "/assets/ads/eurostar-brussels.jpg", "hasAudio": true, "durationMs": 50800, "accent": "#FFD600", "portrait": true},
    {"id": "indianapolis-flamingos", "kind": "video", "brand": "OMEGA", "productName": "OMEGA Speedmaster Moonwatch", "tagline": "Caribbean flamingos at the Indianapolis Zoo · OMEGA Speedmaster Moonwatch", "category": "Watches", "url": "https://www.omegawatches.com/", "productUrl": "https://www.omegawatches.com/", "video": "/assets/ads/indianapolis-flamingos.mp4", "poster": "/assets/ads/indianapolis-flamingos.jpg", "hasAudio": true, "durationMs": 9883, "accent": "#D4AF69", "portrait": true},
    { id: "earthset-nikon", kind: "video", brand: "Nikon", productName: "Nikon Z Series Mirrorless", tagline: "Only One Chance in This Lifetime · Artemis II Earthset · Nikon", category: "Cameras", url: "https://www.nikon.com/", productUrl: "https://www.nikon.com/", video: "/assets/ads/earthset-nikon.mp4?v=4", poster: "/assets/ads/earthset-nikon.jpg", hasAudio: true, durationMs: 53000, accent: "#FFD600", portrait: true, burnedInPlacement: true },
    { id: "avatar-artemis", kind: "video", brand: "OMEGA", productName: "OMEGA Speedmaster Moonwatch", tagline: "Artemis II AVATAR · Organ chips in deep space · Speedmaster Moonwatch", category: "Watches", url: "https://www.omegawatches.com/", productUrl: "https://www.omegawatches.com/", video: "/assets/ads/avatar-artemis.mp4", poster: "/assets/ads/avatar-artemis.jpg", hasAudio: true, durationMs: 75800, accent: "#D4AF69", portrait: true },
    { id: "earthshine-apple", kind: "video", brand: "Apple", productName: "Apple iPhone", tagline: "Earthshine · Artemis II · Christina Koch · Apple iPhone", category: "Phones", url: "https://www.apple.com/iphone/", productUrl: "https://www.apple.com/iphone/", video: "/assets/ads/earthshine-apple.mp4?v=2", poster: "/assets/ads/earthshine-apple.jpg", hasAudio: true, durationMs: 19300, accent: "#F5F5F7", portrait: true, burnedInPlacement: true },
    { id: "cosmic-dawn-trailer", kind: "video", brand: "Nikon", productName: "Nikon Z Series Mirrorless", tagline: "Cosmic Dawn · James Webb Space Telescope trailer · Nikon", category: "Cameras", url: "https://www.nikon.com/", productUrl: "https://www.nikon.com/", video: "/assets/ads/cosmic-dawn-trailer.mp4", poster: "/assets/ads/cosmic-dawn-trailer.jpg", hasAudio: true, durationMs: 76100, accent: "#FFD600", portrait: true },
    { id: "chick-hatching", kind: "video", brand: "GoPro", productName: "GoPro HERO Action Cameras", tagline: "Baby chick hatching · GoPro HERO", category: "Cameras", url: "https://gopro.com/", productUrl: "https://gopro.com/", video: "/assets/ads/chick-hatching.mp4", poster: "/assets/ads/chick-hatching.jpg", hasAudio: true, durationMs: 24500, accent: "#00A3E0", portrait: true },
    { id: "icebucket-adidas", kind: "video", brand: "adidas", productName: "adidas Originals", tagline: "Matt Damon Ice Bucket Challenge · adidas Originals", category: "Apparel", url: "https://www.adidas.com/", productUrl: "https://www.adidas.com/", video: "/assets/ads/icebucket-adidas.mp4", poster: "/assets/ads/icebucket-adidas.jpg", hasAudio: true, durationMs: 114500, accent: "#000000", portrait: true },
    { id: "kinetic-sand", kind: "video", brand: "Apple", productName: "Apple iPhone", tagline: "Oddly satisfying kinetic sand cutting · Apple iPhone", category: "Phones", url: "https://www.apple.com/iphone/", productUrl: "https://www.apple.com/iphone/", video: "/assets/ads/kinetic-sand.mp4", poster: "/assets/ads/kinetic-sand.jpg", hasAudio: true, durationMs: 28500, accent: "#F5F5F7", portrait: true },
    { id: "artemis-testing-reel", kind: "video", brand: "adidas", productName: "adidas Originals", tagline: "Artemis suit and seat testing social reel · adidas Originals", category: "Apparel", url: "https://www.adidas.com/", productUrl: "https://www.adidas.com/", video: "/assets/ads/artemis-testing-reel.mp4", poster: "/assets/ads/artemis-testing-reel.jpg", hasAudio: true, durationMs: 20300, accent: "#000000", portrait: true }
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
    '<section class="bsa-machine" id="bsa-machine" data-testid="spin-machine" aria-label="6-reel slot machine. Match 3 in a row to win, all 6 matching is a jackpot">' +
      '<div class="bsa-console-left">' +
        '<div class="bsa-reels bsa-reels-6" aria-hidden="true"><div class="bsa-reel" data-reel="0"><span data-sym="🎬"><svg class="bsa-ico bsa-ico-clapper" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-clapper"/></svg></span></div><div class="bsa-reel" data-reel="1"><span data-sym="📣"><svg class="bsa-ico bsa-ico-megaphone" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-megaphone"/></svg></span></div><div class="bsa-reel" data-reel="2"><span data-sym="⭐"><svg class="bsa-ico bsa-ico-star" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-star"/></svg></span></div><div class="bsa-reel" data-reel="3"><span data-sym="💎"><svg class="bsa-ico bsa-ico-diamond" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-diamond"/></svg></span></div><div class="bsa-reel" data-reel="4"><span data-sym="🎯"><svg class="bsa-ico bsa-ico-target" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-target"/></svg></span></div><div class="bsa-reel" data-reel="5"><span data-sym="🚀"><svg class="bsa-ico bsa-ico-rocket" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><use href="#bsi-rocket"/></svg></span></div></div>' +
        '<button type="button" class="bsa-spin" id="bsa-spin" data-testid="spin-button"><span class="bsa-spin-word">SPIN</span><span class="bsa-result" id="bsa-result" role="status" aria-live="polite">3 in a row wins. All 6 matching is a jackpot.</span></button>' +
      '</div>' +
      '<div class="bsa-console-right">' +
        '<div class="bsa-hud">' +
          '<div class="bsa-pill"><b id="bsa-spins" data-testid="spin-count">0</b><span>Spins</span></div>' +
          '<div class="bsa-pill"><b id="bsa-wins" data-testid="win-count">0</b><span>Wins</span></div>' +
          '<div class="bsa-pill bsa-points" id="bsa-points-pill" data-testid="points-pill" title="3 in a row = 1 point. 4 in a row = 2 points. 5 in a row = 3 points. Jackpot, all 6 matching = 10 points."><b id="bsa-points" data-testid="points-count">0</b><span>Points</span><span class="bsa-points-pop" id="bsa-points-pop" aria-hidden="true"></span></div>' +
          (MODE === "home"
            ? '<button type="button" class="bsa-pill bsa-scroll-down" id="bsa-scroll-down" data-testid="scroll-down-button" aria-label="Scroll down to see more"><b aria-hidden="true">&#8595;</b><span>Down</span></button>'
            : '<div class="bsa-pill"><b id="bsa-streak">0</b><span>Streak</span></div>') +
          '<button type="button" class="bsa-pill" id="bsa-banked" data-testid="banked-pill" title="Launch or manage banked ads"><b id="bsa-banked-n">0</b><span>Banked</span><span class="bsa-plus" id="bsa-plus" aria-hidden="true">+1 BANKED!</span></button>' +
        '</div>' +
        '<div class="bsa-controls">' +
          '<button type="button" class="bsa-chip" id="bsa-turbo" aria-pressed="false"><span aria-hidden="true">⚡</span> Turbo<span class="bsa-chip-state">: Off</span></button>' +
          '<button type="button" class="bsa-chip" id="bsa-sound" aria-pressed="false"><span aria-hidden="true">🔊</span> Sound<span class="bsa-chip-state">: Off</span></button>' +
          '<button type="button" class="bsa-chip" id="bsa-share"><span aria-hidden="true">↗</span> Share</button>' +
          '<button type="button" class="bsa-chip bsa-claim" id="bsa-claim-open" data-testid="claim-button"><span aria-hidden="true">★</span> Claim<span class="bsa-claim-n" id="bsa-claim-n"></span></button>' +
        '</div>' +
      '</div>' +
    '</section>';
  wrap.insertAdjacentHTML("afterbegin", ICON_SPRITE);
  root.appendChild(wrap);
  /* Keep the homepage dashboard inside the video stage so it stays just above
     the video progress bar, including when the iPhone safe area shortens the stage. */
  if (MODE === "home") {
    var dash = wrap.querySelector(".bsa-console-right");
    var stageEl = wrap.querySelector(".bsa-stage");
    if (dash && stageEl) stageEl.appendChild(dash);
    /* Wins and Banked already appear in the streak bar below the video. */
    ["bsa-wins", "bsa-banked"].forEach(function (id) {
      var node = document.getElementById(id);
      if (!node) return;
      var pill = node.closest(".bsa-pill");
      if (pill) pill.remove();
    });
    var claimButton = document.getElementById("bsa-claim-open");
    if (claimButton) {
      Array.prototype.slice.call(claimButton.childNodes).forEach(function (node) {
        if (node.nodeType === 3 && node.textContent.trim()) {
          var label = document.createElement("span");
          label.className = "bsa-claim-label";
          label.textContent = node.textContent.trim();
          claimButton.replaceChild(label, node);
        }
      });
    }
  }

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
              '<input type="file" id="bsa-file" accept="image/png,image/jpeg,image/webp,image/svg+xml,video/mp4,video/webm,video/quicktime,video/x-m4v,video/hevc,video/h265,.mp4,.m4v,.webm,.mov,.hevc,.h265" aria-label="Upload ad image, logo or video (Optional)" />' +
              '<img id="bsa-thumb" alt="Ad image preview" hidden />' +
              '<video id="bsa-vthumb" class="bsa-vthumb" muted loop playsinline preload="metadata" aria-label="Ad video preview" hidden></video>' +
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
  var slotShownAt = 0, rotateDeadline = 0;
  var stage = $("bsa-stage");
  function clicks() { return lsGet("bs-wall-clicks", {}) || {}; }
  function isPumpStreamsAd(m) {
    if (!m || typeof m !== "object") return false;
    var brand = String(m.brand || "").toLowerCase().replace(/\s+/g, "");
    var url = String(m.url || "").toLowerCase();
    return brand.indexOf("pumpstreams") !== -1 || /(^|\/\/|\.)pumpstreams\.com([\/:?#]|$)/.test(url);
  }
  function myAds() {
    var ads = lsGet("bs-billboard-my-ads", []) || [];
    if (!Array.isArray(ads)) return [];
    var kept = ads.filter(function (m) { return !isPumpStreamsAd(m); });
    // Drop only saved PumpStreams winner ads; other saved ads and all counters stay as they are.
    if (kept.length !== ads.length) lsSet("bs-billboard-my-ads", kept);
    return kept;
  }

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

  /* Uploaded winner-ad videos live in IndexedDB (too large for localStorage); the saved ad keeps only videoKey. */
  var VIDEO_DB = "bs-billboard-ad-videos", VIDEO_STORE = "videos";
  var uploadUrls = {};
  function idbOpen() {
    return new Promise(function (resolve, reject) {
      if (!window.indexedDB) { reject(new Error("no indexedDB")); return; }
      var req;
      try { req = indexedDB.open(VIDEO_DB, 1); } catch (e) { reject(e); return; }
      req.onupgradeneeded = function () { var db = req.result; if (!db.objectStoreNames.contains(VIDEO_STORE)) db.createObjectStore(VIDEO_STORE); };
      req.onsuccess = function () { resolve(req.result); };
      req.onerror = function () { reject(req.error || new Error("indexedDB open failed")); };
      req.onblocked = function () { reject(new Error("indexedDB blocked")); };
    });
  }
  function idbRun(mode, fn) {
    return idbOpen().then(function (db) {
      return new Promise(function (resolve, reject) {
        var tx, req;
        try { tx = db.transaction(VIDEO_STORE, mode); req = fn(tx.objectStore(VIDEO_STORE)); }
        catch (e) { try { db.close(); } catch { /* ignore */ } reject(e); return; }
        tx.oncomplete = function () { db.close(); resolve(req ? req.result : undefined); };
        tx.onerror = function () { db.close(); reject(tx.error || new Error("indexedDB write failed")); };
        tx.onabort = function () { db.close(); reject(tx.error || new Error("indexedDB aborted")); };
      });
    });
  }
  function idbPutVideo(key, blob) { return idbRun("readwrite", function (st) { return st.put(blob, key); }); }
  function idbGetVideo(key) { return idbRun("readonly", function (st) { return st.get(key); }); }
  function idbDeleteVideo(key) { return idbRun("readwrite", function (st) { return st.delete(key); }).catch(function () {}); }
  function pruneUploadVideos(keepAds) {
    var keep = {};
    (keepAds || []).forEach(function (m) { if (m && m.videoKey) keep[m.videoKey] = true; });
    idbRun("readonly", function (st) { return st.getAllKeys(); }).then(function (keys) {
      (keys || []).forEach(function (k) { if (!keep[k]) { idbDeleteVideo(k); if (uploadUrls[k]) { try { URL.revokeObjectURL(uploadUrls[k]); } catch { /* ignore */ } delete uploadUrls[k]; } } });
    }).catch(function () {});
  }
  /* Uploaded winner videos play in full: remember each upload's real length (durationMs) so the
   * rotation keeps it on screen until it finishes instead of falling back to the 6 second default. */
  function readVideoDurationMs(blob) {
    return new Promise(function (resolve) {
      var url, v, done = false, to;
      function finish(ms) { if (done) return; done = true; clearTimeout(to); try { v.removeAttribute("src"); v.load(); } catch { /* ignore */ } try { URL.revokeObjectURL(url); } catch { /* ignore */ } resolve(ms > 0 && isFinite(ms) ? Math.round(ms) : 0); }
      try { url = URL.createObjectURL(blob); v = document.createElement("video"); } catch { resolve(0); return; }
      to = setTimeout(function () { finish(isFinite(v.duration) ? v.duration * 1000 : 0); }, 15000);
      v.preload = "metadata"; v.muted = true; v.playsInline = true;
      v.onloadedmetadata = function () {
        if (v.duration === Infinity) {
          // Some recorded WebM files report no duration until the end is reached.
          v.ondurationchange = function () { if (isFinite(v.duration)) finish(v.duration * 1000); };
          try { v.currentTime = 1e7; } catch { finish(0); }
          return;
        }
        finish(v.duration * 1000);
      };
      v.onerror = function () { finish(0); };
      v.src = url;
    });
  }
  function rememberUploadDuration(key, seconds) {
    if (!isFinite(seconds) || seconds <= 0) return;
    var ms = Math.round(seconds * 1000);
    var ads = myAds(), changed = false;
    ads.forEach(function (m) { if (m && m.videoKey === key && !(Number(m.durationMs) >= ms - 250)) { m.durationMs = ms; changed = true; } });
    if (changed) lsSet("bs-billboard-my-ads", ads);
    pool.forEach(function (sl) { if (sl && sl.videoKey === key && !(Number(sl.durationMs) >= ms - 250)) sl.durationMs = ms; });
    var cur = pool[idx];
    if (cur && cur.videoKey === key) extendCurrentRotation();
  }
  function watchUploadDuration(v, key) {
    var check = function () { if (isFinite(v.duration) && v.duration > 0) rememberUploadDuration(key, v.duration); };
    v.addEventListener("loadedmetadata", check);
    v.addEventListener("durationchange", check);
    if (v.readyState >= 1) check();
  }
  function attachUploadVideo(v, key) {
    watchUploadDuration(v, key);
    function applyUrl(url) {
      if (!url || !v.isConnected && !v.parentNode) return;
      v.src = url;
      var card = v.closest ? v.closest(".bsa-ad") : null;
      if (!card || card.getAttribute("data-testid") === "billboard-ad") { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
    }
    if (uploadUrls[key]) { applyUrl(uploadUrls[key]); return; }
    idbGetVideo(key).then(function (blob) {
      if (!blob) return;
      if (!uploadUrls[key]) uploadUrls[key] = URL.createObjectURL(blob);
      applyUrl(uploadUrls[key]);
    }).catch(function () {});
  }

  /* Raw camera and screen-recording names are not product titles. */
  function isFileNameTitle(value) {
    var t = String(value == null ? "" : value).trim();
    if (!t) return false;
    return /^(screen[\s_-]*(recording|record|shot|capture)|rp[\s_-]*replay)/i.test(t) ||
      /^(img|vid|video|dsc|dscn|mov|pxl|mvi|gopr|gx)[\s_-]*\d/i.test(t) ||
      /\.(mp4|mov|m4v|webm|avi|mkv|3gp|ogv|wmv|flv|mpeg|mpg|png|jpe?g|webp|gif|heic|heif)(\s*\(\d+\))?\s*$/i.test(t);
  }
  function adDisplayTitle(slot, url) {
    var label = String(slot.productName || slot.brand || "");
    var derived = !slot.productName && slot.titleFromFile === true;
    if (derived || isFileNameTitle(label)) return domainOf(url);
    return label;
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
    var vkey = winner && !img && typeof slot.videoKey === "string" && /^winner-[0-9]+$/.test(slot.videoKey) ? slot.videoKey : "";
    var stock = !img && !vkey;
    if (winner && stock) a.classList.add("is-stock");
    if (winner && img) a.classList.add("has-upload");
    if (vkey) { a.classList.add("has-upload", "has-upload-video"); a.setAttribute("data-has-audio", "false"); }
    var cardTitle = adDisplayTitle(slot, url);
    a.setAttribute("aria-label", (winner ? "Winner ad: " : "") + (cardTitle ? cardTitle + " — " : "") + "visit " + domainOf(url));

    var visual = el("span", "bsa-ad-visual" + (img || vkey ? " has-img" : " is-stock"));
    if (vkey) {
      var uv = document.createElement("video");
      uv.className = "bsa-video bsa-upload-video";
      uv.muted = true; uv.defaultMuted = true; uv.loop = true; uv.autoplay = true; uv.playsInline = true;
      uv.setAttribute("muted", ""); uv.setAttribute("autoplay", ""); uv.setAttribute("loop", "");
      uv.setAttribute("playsinline", ""); uv.setAttribute("webkit-playsinline", "");
      uv.setAttribute("preload", "auto"); uv.setAttribute("disablepictureinpicture", "");
      uv.setAttribute("aria-hidden", "true"); uv.tabIndex = -1;
      uv.setAttribute("data-video-key", vkey);
      visual.appendChild(uv);
      attachUploadVideo(uv, vkey);
      a.appendChild(visual);
      a.appendChild(el("span", "bsa-winner-badge", "WINNER"));
      a.addEventListener("click", function () {
        var cc = clicks(); cc[slot.id] = (cc[slot.id] || 0) + 1; lsSet("bs-wall-clicks", cc); renderClicks();
        try { fetch("https://abacus.jasoncameron.dev/hit/billboardslots.com/wall-" + encodeURIComponent(slot.id), { method: "GET", keepalive: true }).catch(function () {}); } catch { /* optional */ }
      });
      return a;
    }
    var art = document.createElement("img");
    art.src = img || stockSvg(slot);
    art.alt = img ? (cardTitle ? cardTitle + " ad image" : "Ad image") : "";
    if (!img) art.setAttribute("aria-hidden", "true");
    art.decoding = "async";
    visual.appendChild(art);
    if (!img) visual.appendChild(el("span", "bsa-ad-letter", (cardTitle || "?").trim().charAt(0).toUpperCase()));
    a.appendChild(visual);

    if (MODE !== "home") {
      a.appendChild(el("span", "bsa-ad-shade"));
      var body = el("span", "bsa-ad-body");
      var imageHeadline = slot.tagline || slot.pitch || "";
      body.appendChild(el("span", "bsa-ad-brand", cardTitle));
      body.appendChild(el("span", "bsa-ad-head", isFileNameTitle(imageHeadline) && winner ? "" : imageHeadline));
      a.appendChild(body);
    }
    if (winner) a.appendChild(el("span", "bsa-winner-badge", "WINNER"));
    a.addEventListener("click", function () {
      var cc = clicks(); cc[slot.id] = (cc[slot.id] || 0) + 1; lsSet("bs-wall-clicks", cc); renderClicks();
      try { fetch("https://abacus.jasoncameron.dev/hit/billboardslots.com/wall-" + encodeURIComponent(slot.id), { method: "GET", keepalive: true }).catch(function () {}); } catch { /* optional */ }
    });
    return a;
  }
  function videoCard(slot, url, vid) {
    var productLabel = adDisplayTitle(slot, url);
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
    myAds().forEach(function (m) { if (!pv || m.id !== pv.id) winners.push(m); });
    // Newest videos first: the newest set (newestSet: true, at the front of videoRotation) plays before saved winner ads.
    // Saved winner ads stay in the queue right after the newest set. A preview link opened on purpose still shows its ad first.
    var vids = videoAds();
    var newest = 0;
    while (newest < vids.length && vids[newest].newestSet === true) newest++;
    if (pv && !isPumpStreamsAd(pv)) pool = [pv].concat(vids.slice(0, newest), winners, vids.slice(newest));
    else pool = vids.slice(0, newest).concat(winners, vids.slice(newest));
    pool = pool.filter(function (s) { return safeUrl(s.url); });
  }
  function currentRotateMs() {
    var s = pool[idx];
    var d = s && Number(s.durationMs);
    return d && d >= 3000 ? d : ROTATE_MS;
  }
  /* Keep an uploaded winner video on screen for its whole length, measured from when it was shown. */
  function extendCurrentRotation() {
    var cur = pool[idx];
    if (!cur || !cur.videoKey || !slotShownAt) return;
    var total = currentRotateMs();
    var wantEnd = slotShownAt + total;
    if (wantEnd > rotateDeadline + 50) {
      clearTimeout(timer);
      rotateDeadline = wantEnd;
      timer = setTimeout(tick, Math.max(0, wantEnd - Date.now()));
    }
    syncProgress(total, Date.now() - slotShownAt);
  }
  function syncProgress(total, elapsed) {
    var bar = $("bsa-progress-bar");
    bar.style.animation = "none";
    void bar.offsetWidth;
    bar.style.animation = "";
    bar.style.animationDuration = (total / 1000) + "s";
    bar.style.animationDelay = (-Math.max(0, Math.min(elapsed, total)) / 1000) + "s";
  }
  function restartProgress() {
    var bar = $("bsa-progress-bar");
    bar.style.animationDelay = "";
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
    var label = adDisplayTitle(slot, url);
    var dom = domainOf(url);
    try { var path = new URL(url).pathname.replace(/\/+$/, ""); if (path && path !== "/") dom += path; } catch { /* keep host */ }
    a.href = url;
    a.hidden = false;
    a.setAttribute("aria-label", "Visit " + (label || dom) + (label === dom ? " - featured product placement" : " - featured product placement (" + dom + ")"));
    a.setAttribute("data-slot-id", slot.id || "");
    var name = a.querySelector(".bs-top-ad-name"); if (name) name.textContent = label;
    var d = a.querySelector(".bs-top-ad-domain");
    if (d) {
      var duplicate = label !== String(slot.productName || slot.brand || "") && label === dom;
      d.textContent = duplicate ? "" : dom;
      d.style.display = duplicate ? "none" : "";
    }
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
    slotShownAt = Date.now();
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
  function startRotation() { clearTimeout(timer); var ms = currentRotateMs(); rotateDeadline = Date.now() + ms; timer = setTimeout(tick, ms); }
  $("bsa-next").addEventListener("click", function (e) { e.stopPropagation(); show(idx + 1, 1); });
  $("bsa-prev").addEventListener("click", function (e) { e.stopPropagation(); show(idx - 1, -1); });

  /* v18: TikTok-style horizontal swipe anywhere on the video. The current ad follows the finger,
     the neighbouring ad slides in beside it, and on release it snaps to the next/previous ad
     (low distance or a quick flick) or back. Vertical gestures are left to the page scroll. */
  (function enableSwipe() {
    var pid = null, sx = 0, sy = 0, axis = null, dx = 0, lastX = 0, lastT = 0, vx = 0;
    var cur = null, neigh = null, neighDir = 0, dragged = false, settling = false, suppressClick = false;
    stage.style.touchAction = "pan-y";
    function activeAd() { return stage.querySelector(".bsa-ad[data-testid='billboard-ad']"); }
    function wrap(i) { var n = pool.length; return ((i % n) + n) % n; }
    function setX(node, x, animate) {
      if (!node) return;
      node.style.transition = animate ? "transform .26s cubic-bezier(.22,.8,.3,1)" : "none";
      node.style.transform = "translate3d(" + Math.round(x) + "px,0,0)";
    }
    function clearInline(node) { if (!node) return; node.style.transition = ""; node.style.transform = ""; }
    function dropPreviews() {
      stage.querySelectorAll(".bsa-swipe-preview").forEach(function (n) {
        n.querySelectorAll("video").forEach(function (v) { try { v.pause(); } catch (e) { /* ignore */ } });
        n.remove();
      });
      neigh = null; neighDir = 0;
    }
    function placeNeighbor(dir) {
      if (neigh && neighDir === dir) return;
      dropPreviews();
      if (pool.length < 2) return;
      var card = adCard(pool[wrap(idx + dir)]);
      if (!card) return;
      card.classList.add("bsa-swipe-preview");
      card.classList.remove("in-next", "in-prev");
      card.removeAttribute("data-testid");
      card.setAttribute("aria-hidden", "true");
      card.setAttribute("tabindex", "-1");
      card.style.pointerEvents = "none";
      stage.insertBefore(card, stage.querySelector(".bsa-count-badge"));
      card.querySelectorAll("video").forEach(function (v) { v.muted = true; var p = v.play(); if (p && p.catch) p.catch(function () {}); });
      var poster = card.classList.contains("is-video") ? safeAsset(pool[wrap(idx + dir)].poster) : "";
      if (poster) {
        // Show the neighbour's poster straight away; reveal its videos once they have frames.
        var pimg = document.createElement("img");
        pimg.className = "bsa-swipe-poster"; pimg.src = poster; pimg.alt = ""; pimg.setAttribute("aria-hidden", "true");
        card.insertBefore(pimg, card.firstChild);
        card.classList.add("await-video");
        var main = card.querySelector("video.bsa-video");
        if (main) {
          var reveal = function () { if (main.readyState >= 2) card.classList.remove("await-video"); };
          main.addEventListener("loadeddata", reveal); main.addEventListener("playing", reveal); main.addEventListener("timeupdate", reveal);
          reveal();
        } else card.classList.remove("await-video");
      }
      neigh = card; neighDir = dir;
    }
    /* Keep the neighbouring videos buffered so the incoming ad is visible while the finger drags. */
    var warmed = {};
    function warmNeighbors() {
      if (pool.length < 2) return;
      [1, -1].forEach(function (d) {
        var sl = pool[wrap(idx + d)];
        var src = sl && sl.kind === "video" ? safeAsset(sl.video) : "";
        if (!src || warmed[src]) return;
        warmed[src] = true;
        try { var v = document.createElement("video"); v.muted = true; v.preload = "auto"; v.src = src; v.load(); } catch (e) { /* ignore */ }
        var ps = safeAsset(sl.poster);
        if (ps) { var im = new Image(); im.src = ps; }
      });
    }
    setTimeout(warmNeighbors, 1500);
    function paint(x) {
      var w = stage.clientWidth || 1;
      if (pool.length < 2) x = x * 0.25;
      else if (Math.abs(x) > 1) placeNeighbor(x < 0 ? 1 : -1);
      setX(cur, x, false);
      if (neigh) setX(neigh, x + (neighDir > 0 ? w : -w), false);
    }
    function resumeRotation() {
      boardEl.classList.remove("is-paused");
      setTimeout(function () { touchPause = false; restartProgress(); startRotation(); }, 1200);
    }
    function promote(dir) {
      var slot = pool[wrap(idx + dir)];
      var card = neigh;
      idx = wrap(idx + dir);
      currentId = slot.id;
      card.classList.remove("bsa-swipe-preview");
      card.style.pointerEvents = "";
      card.removeAttribute("aria-hidden");
      card.removeAttribute("tabindex");
      card.setAttribute("data-testid", "billboard-ad");
      clearInline(card);
      neigh = null; neighDir = 0;
      stage.querySelectorAll(".bsa-ad").forEach(function (o) {
        if (o === card) return;
        o.querySelectorAll("video").forEach(function (ov) { try { ov.muted = true; ov.pause(); } catch (e) { /* ignore */ } });
        o.remove();
      });
      updateTopAd(slot);
      setMotionScene(slot);
      stage.classList.toggle("has-video", slot.kind === "video");
      spotStart = performance.now();
      playVideos(card);
      $("bsa-live").textContent = liveText();
      $("bsa-board").setAttribute("data-pool", String(pool.length));
      $("bsa-board").setAttribute("data-pool-ids", pool.map(function (x) { return x.id; }).join(","));
      renderClicks();
      warmNeighbors();
    }
    function onDown(e) {
      if (settling || pid !== null) return;
      if (e.pointerType === "mouse" && e.button !== 0) return;
      if (e.target && e.target.closest && e.target.closest("button")) return;
      pid = e.pointerId; sx = lastX = e.clientX; sy = e.clientY;
      lastT = performance.now(); axis = null; dx = 0; vx = 0; dragged = false;
      cur = activeAd();
    }
    function onMove(e) {
      if (pid === null || e.pointerId !== pid) return;
      var mx = e.clientX - sx, my = e.clientY - sy;
      if (!axis) {
        if (Math.abs(mx) < 7 && Math.abs(my) < 7) return;
        if (Math.abs(mx) >= 7 && Math.abs(mx) > Math.abs(my) * 1.15) {
          axis = "x";
          try { stage.setPointerCapture(pid); } catch (err) { /* ignore */ }
          clearTimeout(timer);
          touchPause = true; boardEl.classList.add("is-paused");
          stage.classList.add("is-swiping");
        } else if (Math.abs(my) >= Math.abs(mx)) { axis = "y"; return; }
        else return;
      }
      if (axis !== "x") return;
      if (e.cancelable) e.preventDefault();
      var now = performance.now(), dt = now - lastT;
      if (dt > 0) vx = 0.7 * ((e.clientX - lastX) / dt) + 0.3 * vx;
      lastX = e.clientX; lastT = now;
      dx = mx; dragged = true;
      if (!cur || !cur.isConnected) cur = activeAd();
      paint(dx);
    }
    function onUp(e, cancelled) {
      if (pid === null || (e && e.pointerId !== pid)) return;
      try { if (stage.hasPointerCapture && stage.hasPointerCapture(pid)) stage.releasePointerCapture(pid); } catch (err) { /* ignore */ }
      pid = null;
      stage.classList.remove("is-swiping");
      if (axis !== "x" || !dragged) { axis = null; return; }
      axis = null;
      suppressClick = true;
      setTimeout(function () { suppressClick = false; }, 400);
      if (performance.now() - lastT > 90) vx = 0;
      var w = stage.clientWidth || 1;
      var dir = dx < 0 ? 1 : -1;
      var far = Math.abs(dx) >= Math.max(22, Math.min(32, w * 0.07));
      var flick = Math.abs(dx) >= 12 && Math.abs(vx) >= 0.25 && (vx < 0) === (dx < 0);
      var commit = !cancelled && pool.length > 1 && (far || flick) && neigh && neighDir === dir;
      settling = true;
      if (commit) {
        setX(cur, dir > 0 ? -w : w, true);
        setX(neigh, 0, true);
        setTimeout(function () { promote(dir); settling = false; resumeRotation(); }, 270);
      } else {
        setX(cur, 0, true);
        if (neigh) setX(neigh, neighDir > 0 ? w : -w, true);
        setTimeout(function () { clearInline(cur); dropPreviews(); settling = false; resumeRotation(); }, 270);
      }
      dx = 0;
    }
    stage.addEventListener("pointerdown", onDown);
    stage.addEventListener("pointermove", onMove, { passive: false });
    stage.addEventListener("pointerup", function (e) { onUp(e, false); });
    stage.addEventListener("pointercancel", function (e) { onUp(e, true); });
    stage.addEventListener("dragstart", function (e) { if (dragged) e.preventDefault(); });
    stage.addEventListener("click", function (e) {
      if (!suppressClick) return;
      suppressClick = false;
      e.preventDefault(); e.stopPropagation();
    }, true);
    ["bsa-next", "bsa-prev"].forEach(function (id) {
      $(id).addEventListener("click", function () { if (settling) { clearInline(cur); dropPreviews(); settling = false; } }, true);
    });
  })();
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
    if ($("bsa-wins")) $("bsa-wins").textContent = String(S.wins);
    if ($("bsa-streak")) $("bsa-streak").textContent = String(S.streak);
    if ($("bsa-banked-n")) $("bsa-banked-n").textContent = String(S.banked);
    var ptsEl = $("bsa-points");
    if (ptsEl) ptsEl.textContent = String(points);
    $("bsa-bank-total").textContent = String(S.banked);
    var claim = $("bsa-claim-open");
    /* The number on Claim is the points total, so it goes up whenever a spin wins points.
       Claiming itself still opens the banked billboard slots, and stays tied to the banked count. */
    points = readPoints();
    $("bsa-claim-n").textContent = points > 0 ? " (" + points + ")" : "";
    claim.classList.toggle("has-banked", S.banked > 0);
    claim.disabled = !(S.banked > 0);
    var claimBits = [];
    if (points > 0) claimBits.push(points + (points === 1 ? " point" : " points"));
    claimBits.push(S.banked > 0 ? S.banked + " banked ad" + (S.banked > 1 ? "s" : "") : "no banked ads yet");
    claim.setAttribute("aria-label", "Claim: " + claimBits.join(", "));
  }
  function celebratePoints(gained, isJackpot) {
    var pill = $("bsa-points-pill");
    var pop = $("bsa-points-pop");
    if (pill) {
      pill.classList.remove("is-gain", "is-mid-gain", "is-jackpot-gain");
      void pill.offsetWidth;
      pill.classList.add(isJackpot ? "is-jackpot-gain" : gained > 1 ? "is-mid-gain" : "is-gain");
      clearTimeout(celebratePoints.t);
      celebratePoints.t = setTimeout(function () { pill.classList.remove("is-gain", "is-mid-gain", "is-jackpot-gain"); }, isJackpot ? 2600 : 1600);
    }
    if (pop) {
      pop.textContent = "+" + gained;
      pop.className = "bsa-points-pop" + (isJackpot ? " is-jackpot" : gained > 1 ? " is-mid" : " is-point");
      void pop.offsetWidth;
      pop.classList.add("is-on");
    }
    if (isJackpot) {
      var machine = $("bsa-machine");
      if (machine) {
        machine.classList.remove("is-jackpot-party");
        void machine.offsetWidth;
        machine.classList.add("is-jackpot-party");
        clearTimeout(celebratePoints.j);
        celebratePoints.j = setTimeout(function () { machine.classList.remove("is-jackpot-party"); }, 2600);
      }
    }
  }
  function flashBanked() {
    var pill = $("bsa-banked"); var plus = $("bsa-plus");
    if (!pill || !plus) return;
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
  /* v16: one machine, one row of 6 reels.
     Win = 3 or more matching symbols in a row anywhere across the six (positions 1-2-3, 2-3-4, 3-4-5, 4-5-6, or longer).
     Jackpot = all 6 matching. */
  var REEL_STRIP = SYMBOLS.slice(0, 8);
  function spinReel() { return REEL_STRIP[Math.floor(rand() * REEL_STRIP.length)]; }
  function runsOf(o) {
    var runs = [], i = 0;
    while (i < o.length) {
      var j = i;
      while (j + 1 < o.length && o[j + 1] === o[i]) j++;
      runs.push({ start: i, len: j - i + 1, sym: o[i] });
      i = j + 1;
    }
    return runs;
  }
  function classifyReels(o) {
    var runs = runsOf(o);
    var allSix = runs.length === 1 && runs[0].len === 6;
    var winIdx = [], best = 0, pairs = [];
    runs.forEach(function (r) {
      if (r.len >= 3) { best = Math.max(best, r.len); for (var k = r.start; k < r.start + r.len; k++) winIdx.push(k); }
      else if (r.len === 2) pairs.push(r);
    });
    var kind = allSix ? "jackpot" : winIdx.length ? "win" : pairs.length ? "hot" : "none";
    /* Anticipation: a reel slows when the two reels before it match and it could complete 3 in a row,
       or when it is the last reel and the first five all match (it could complete all six). */
    var anticReels = [];
    for (var i = 2; i < 6; i++) {
      var run = 0;
      for (var m = i - 1; m >= 0 && o[m] === o[i - 1]; m--) run++;
      if (run === 2 || (i === 5 && run === 5)) anticReels.push(i);
    }
    return { kind: kind, reels: o.slice(), winIdx: winIdx, bestRun: allSix ? 6 : best, anticReels: anticReels,
      anticipate: anticReels.length > 0, nearMiss: kind === "hot", pairs: pairs.map(function (p) { return p.start; }) };
  }
  function pickOutcome() {
    return classifyReels([spinReel(), spinReel(), spinReel(), spinReel(), spinReel(), spinReel()]);
  }
  function simulateOdds(n) {
    n = n || 2000; var jack = 0, wins = 0, antic = 0, two = 0;
    for (var i = 0; i < n; i++) { var o = pickOutcome(); if (o.kind === "jackpot") jack++; if (o.kind === "win") wins++; if (o.anticipate) antic++; if (o.nearMiss) two++; }
    return { spins: n, jackpots: jack, jackpotRate: jack / n, wins: wins, winRate: wins / n, anticipation: antic, anticipationRate: antic / n, nearMiss: two };
  }
  window.BSArcadeOdds = { simulate: simulateOdds, classify: classifyReels, symbols: REEL_STRIP.slice(), pointsFor: pointsFor, points: function () { return readPoints(); } };

  /* v15: scrolling reel strips, left-to-right stops, anticipation crawl, streak meter. */
  var STREAK_GOAL = 3;
  function symbolSpan(sym, cls) {
    var span = document.createElement("span");
    if (cls) span.className = cls;
    setReelSymbol(span, sym);
    return span;
  }
  function currentSym(reel) {
    var n = reel.querySelector("[data-sym]");
    return (n && n.getAttribute("data-sym")) || REEL_STRIP[0];
  }
  function showFinal(reel, sym) {
    var strip = el("div", "bsa-strip");
    strip.appendChild(symbolSpan(sym, "is-final"));
    reel.textContent = "";
    reel.appendChild(strip);
    reel.style.removeProperty("--bsa-cell");
  }
  reels.forEach(function (reel) { showFinal(reel, currentSym(reel)); });

  var reelsBox = wrap.querySelector(".bsa-reels-6");
  if (reelsBox && !reelsBox.querySelector(".bsa-payline")) {
    reelsBox.insertAdjacentHTML("beforeend",
      '<span class="bsa-coins" id="bsa-coins" aria-hidden="true"></span>');
  }
  var machineEl = $("bsa-machine");
  if (machineEl && !$("bsa-goal")) {
    var goal = el("div", "bsa-goal");
    goal.id = "bsa-goal";
    goal.setAttribute("aria-hidden", "true");
    goal.innerHTML = '<span class="bsa-goal-label" id="bsa-goal-label">Streak 0/3</span><span class="bsa-goal-track"><span id="bsa-goal-fill"></span></span><span class="bsa-goal-meta" id="bsa-goal-meta">Banked 0</span>';
    goal.insertAdjacentHTML("beforeend", '<span class="bsa-winburst" id="bsa-winburst" aria-hidden="true"></span>');
    var left = machineEl.querySelector(".bsa-console-left");
    if (left) left.insertBefore(goal, left.firstChild);
  }

  function renderGoal() {
    var label = $("bsa-goal-label"), fill = $("bsa-goal-fill"), meta = $("bsa-goal-meta"), goal = $("bsa-goal");
    if (!label || !fill) return;
    var streak = S.streak || 0;
    var shown = Math.min(streak, STREAK_GOAL);
    fill.style.width = (shown / STREAK_GOAL * 100) + "%";
    if (streak >= 2) label.textContent = "COMBO x" + streak;
    else label.textContent = "Streak " + streak + "/" + STREAK_GOAL;
    if (meta) meta.textContent = "Wins " + (S.wins || 0) + " · Banked " + (S.banked || 0);
    if (goal) goal.classList.toggle("is-combo", streak >= 2);
    var pill = $("bsa-streak") && $("bsa-streak").parentNode;
    if (pill) pill.classList.toggle("is-combo", streak >= 2);
  }

  function clearReelStates() {
    var machine = $("bsa-machine");
    machine.classList.remove("is-jackpot", "is-win", "is-anticipate", "is-nearmiss", "win-row-0", "win-row-1", "is-spinning");
    reels.forEach(function (r) { r.classList.remove("is-anticipate", "is-win", "is-near", "is-miss", "is-spinning", "is-stop", "is-stopped"); });
    var burst = $("bsa-winburst"); if (burst) { burst.textContent = ""; burst.className = "bsa-winburst"; }
    var pop = $("bsa-points-pop"); if (pop) { pop.textContent = ""; pop.className = "bsa-points-pop"; }
    var coins = $("bsa-coins"); if (coins) coins.innerHTML = "";
  }

  function cellH(reel) { return Math.max(1, reel.clientHeight || 46); }

  function buildStrip(reel, finalSym, count) {
    var h = cellH(reel);
    reel.style.setProperty("--bsa-cell", h + "px");
    var strip = el("div", "bsa-strip");
    strip.appendChild(symbolSpan(currentSym(reel)));
    for (var i = 1; i < count - 1; i++) strip.appendChild(symbolSpan(REEL_STRIP[Math.floor(Math.random() * REEL_STRIP.length)]));
    strip.appendChild(symbolSpan(finalSym, "is-final"));
    strip.appendChild(symbolSpan(REEL_STRIP[Math.floor(Math.random() * REEL_STRIP.length)], "is-after"));
    reel.textContent = "";
    reel.appendChild(strip);
    return { strip: strip, h: h, end: -(count - 1) * h };
  }

  function runStrip(reel, finalSym, duration, anticipate, reduce) {
    if (reduce || !reel.animate) {
      showFinal(reel, finalSym);
      return Promise.resolve();
    }
    var count = Math.max(12, Math.round(duration / (turbo ? 42 : 58)));
    var built = buildStrip(reel, finalSym, count);
    var end = built.end, h = built.h;
    var frames = anticipate ? [
      { transform: "translateY(0px)", filter: "blur(2.4px)", offset: 0 },
      { transform: "translateY(" + (end * 0.62) + "px)", filter: "blur(2.2px)", offset: 0.48 },
      { transform: "translateY(" + (end * 0.86) + "px)", filter: "blur(1.1px)", offset: 0.78 },
      { transform: "translateY(" + (end - h * 0.22) + "px)", filter: "blur(0px)", offset: 0.94 },
      { transform: "translateY(" + end + "px)", filter: "blur(0px)", offset: 1 }
    ] : [
      { transform: "translateY(0px)", filter: "blur(2.2px)", offset: 0 },
      { transform: "translateY(" + (end * 0.88) + "px)", filter: "blur(1.4px)", offset: 0.78 },
      { transform: "translateY(" + (end - h * 0.2) + "px)", filter: "blur(0px)", offset: 0.93 },
      { transform: "translateY(" + end + "px)", filter: "blur(0px)", offset: 1 }
    ];
    var anim = built.strip.animate(frames, { duration: duration, easing: "linear", fill: "forwards" });
    return anim.finished.catch(function () {});
  }

  function burstCoins(rows) {
    var box = $("bsa-coins"); if (!box) return;
    box.innerHTML = "";
    var colors = ["#FFD23F", "#FFF6B0", "#F5A20A", "#C9F23A", "#ffffff"];
    for (var i = 0; i < 18; i++) {
      var c = el("i", "bsa-coin");
      var span = rows && rows.length ? rows : [0, 1, 2, 3, 4, 5];
      var k = span[i % span.length];
      c.style.left = ((k + 0.2 + Math.random() * 0.6) / 6 * 100) + "%";
      c.style.setProperty("--dx", ((Math.random() - 0.5) * 46) + "px");
      c.style.setProperty("--dy", (-18 - Math.random() * 42) + "px");
      c.style.background = colors[i % colors.length];
      c.style.animationDelay = (Math.random() * 0.18) + "s";
      box.appendChild(c);
    }
    clearTimeout(burstCoins.t);
    burstCoins.t = setTimeout(function () { box.innerHTML = ""; }, 1400);
  }

  function spin() {
    if (spinning) return;
    spinning = true;
    S.spins += 1; save(); renderHud(); renderGoal();
    result("Spinning…");
    var machine = $("bsa-machine");
    clearReelStates();
    machine.classList.add("is-spinning");
    var spinBtn = $("bsa-spin");
    spinBtn.classList.add("is-busy");
    spinBtn.setAttribute("aria-busy", "true");
    var outcome = pickOutcome();
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var gap = reduce ? 70 : turbo ? 120 : 230;
    var first = reduce ? 160 : turbo ? 420 : 760;
    var stops = [];
    for (var sIdx = 0; sIdx < reels.length; sIdx++) stops[sIdx] = first + sIdx * gap;
    var anticExtra = reduce ? 160 : turbo ? 360 : 820;
    outcome.anticReels.forEach(function (ai) {
      stops[ai] += anticExtra;
      for (var j = ai + 1; j < stops.length; j++) stops[j] = Math.max(stops[j], stops[j - 1] + gap);
    });

    tone(240, 0.08, "triangle", 0, 0.08);
    var stopped = 0;
    reels.forEach(function (reel, i) {
      reel.classList.add("is-spinning");
      reel.classList.remove("is-stop", "is-stopped");
      var antic = outcome.anticReels.indexOf(i) >= 0;
      var startDelay = 0;
      runStrip(reel, outcome.reels[i], stops[i], antic, reduce);
      if (antic) {
        var anticAt = stops[i - 1];
        setTimeout(function () {
          if (!reel.classList.contains("is-spinning")) return;
          reel.classList.add("is-anticipate");
          machine.classList.add("is-anticipate");
          result(i === 5 && outcome.reels[0] === outcome.reels[4] && outcome.reels[3] === outcome.reels[4] && outcome.reels[2] === outcome.reels[4] ? "5 in a row… jackpot?" : "2 in a row… hold on!", "hot");
          var ticks = turbo ? 4 : 7;
          for (var k = 0; k < ticks; k++) tone(480 + k * 55, 0.06, "square", k * 0.09, 0.07);
        }, Math.max(0, anticAt));
      }
      setTimeout(function () {
        reel.classList.remove("is-spinning", "is-anticipate");
        reel.classList.add("is-stop", "is-stopped");
        showFinal(reel, outcome.reels[i]);
        tone(160 + i * 28, 0.09, "triangle", 0, 0.13);
        stopped += 1;
        if (stopped === reels.length) {
          machine.classList.remove("is-anticipate", "is-spinning");
          spinBtn.classList.remove("is-busy");
          spinBtn.removeAttribute("aria-busy");
          finish(outcome);
        }
      }, stops[i] + startDelay);
    });
  }

  function markNear(outcome) {
    (outcome.pairs || []).forEach(function (st) {
      reels[st].classList.add("is-near"); reels[st + 1].classList.add("is-near");
      if (st + 2 < reels.length) reels[st + 2].classList.add("is-miss");
      else if (st > 0) reels[st - 1].classList.add("is-miss");
    });
  }

  function finish(outcome) {
    spinning = false;
    var machine = $("bsa-machine");
    if (outcome.kind === "jackpot" || outcome.kind === "win") {
      var isJackpot = outcome.kind === "jackpot";
      S.wins += 1; S.streak += 1; S.best = Math.max(S.best, S.streak);
      if (isJackpot) S.banked += 1; // jackpots bank a billboard slot, as before
      var gained = pointsFor(outcome);
      if (gained) addPoints(gained);
      save();
      machine.classList.add(isJackpot ? "is-jackpot" : "is-win");
      outcome.winIdx.forEach(function (k) { reels[k].classList.add("is-win"); });
      var combo = S.streak >= 2 ? " · COMBO x" + S.streak : "";
      var goalHit = S.streak > 0 && S.streak % STREAK_GOAL === 0 ? " · STREAK " + S.streak + "!" : "";
      if (isJackpot) result("JACKPOT! ALL 6 MATCH · +10 POINTS · +1 BANKED · Banked: " + S.banked + combo + goalHit, "win");
      else result("WIN! " + outcome.bestRun + " IN A ROW · +" + gained + (gained === 1 ? " POINT" : " POINTS") + combo + goalHit, "win");
      var burst = $("bsa-winburst");
      if (burst) {
        burst.textContent = isJackpot ? "+10 JACKPOT" : "+" + gained;
        burst.classList.toggle("is-jackpot", isJackpot);
        burst.classList.toggle("is-point", !isJackpot && gained === 1);
        burst.classList.toggle("is-mid", !isJackpot && gained > 1);
        burst.classList.add("is-on");
        clearTimeout(finish.bt);
        finish.bt = setTimeout(function () { burst.classList.remove("is-on", "is-jackpot", "is-point", "is-mid"); }, isJackpot ? 2600 : 1800);
        celebratePoints(gained, isJackpot);
      }
      if (isJackpot) flashBanked();
      [523, 659, 784, 1046, 1318, 1568].slice(0, isJackpot ? 6 : 4).forEach(function (f, i) { tone(f, 0.22, "triangle", i * 0.1, 0.15); });
      burstCoins(outcome.winIdx);
      confetti(isJackpot ? (S.streak >= 2 ? 160 : 140) : (S.streak >= 2 ? 70 : 50));
    } else if (outcome.nearMiss) {
      S.streak = 0; save();
      machine.classList.add("is-nearmiss");
      markNear(outcome);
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
    renderGoal();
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
    var colors = ["#8E2FE3", "#F02B9E", "#C9F23A", "#FFA62B", "#FFD23F", "#ffffff"];
    var parts = [];
    var floor = Math.max(90, H * 0.42);
    for (var i = 0; i < count; i++) parts.push({ x: W / 2 + (Math.random() - .5) * W * .55, y: Math.max(floor, H * .72), vx: (Math.random() - .5) * 12, vy: -Math.random() * 9 - 2, s: 4 + Math.random() * 6, c: colors[i % colors.length], r: Math.random() * Math.PI, vr: (Math.random() - .5) * .3, floor: floor });
    var start = Date.now();
    (function frame() {
      ctx.clearRect(0, 0, W, H);
      parts.forEach(function (p) { p.vy += 0.35; p.x += p.vx; p.y += p.vy; if (p.y < p.floor) { p.y = p.floor; p.vy = Math.abs(p.vy) * 0.4; } p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.beginPath(); ctx.arc(0, 0, p.s * 0.55, 0, 6.2832); ctx.fill(); ctx.restore(); });
      if (Date.now() - start < 2600) requestAnimationFrame(frame); else { ctx.clearRect(0, 0, W, H); canvas.hidden = true; }
    })();
  }

  /* ---------------- modal ---------------- */
  var launchMode = "win"; // "win" consumes an unclaimed win; "redeem" consumes a banked credit
  var pendingImg = "";
  var pendingVideo = null; // { blob, type, name } chosen video, stored in IndexedDB on launch
  var pendingVideoUrl = "";
  var fileSeq = 0;
  var fileBusy = false;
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
  if ($("bsa-banked")) $("bsa-banked").addEventListener("click", function () {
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
  function clearVideoPreview() {
    var vt = $("bsa-vthumb");
    if (vt) { try { vt.pause(); } catch { /* ignore */ } vt.removeAttribute("src"); try { vt.load(); } catch { /* ignore */ } vt.hidden = true; }
    if (pendingVideoUrl) { try { URL.revokeObjectURL(pendingVideoUrl); } catch { /* ignore */ } pendingVideoUrl = ""; }
  }
  function videoKind(file) {
    var t = String(file.type || "").toLowerCase();
    var n = String(file.name || "").toLowerCase();
    if (/\.(mp4|m4v)$/.test(n) && (!t || t === "application/octet-stream" || t.indexOf("video/") === 0)) return "video/mp4";
    if (t === "video/mp4" || t === "video/x-m4v" || t === "video/m4v") return "video/mp4";
    if (t === "video/webm" || ((!t || t === "application/octet-stream") && /\.webm$/.test(n))) return "video/webm";
    if (t === "video/quicktime" || t === "video/mov" || t === "video/x-quicktime" || ((!t || t === "application/octet-stream") && /\.mov$/.test(n))) return "video/quicktime";
    if (/\.(mov|qt)$/.test(n) && (!t || t === "application/octet-stream" || t.indexOf("video/") === 0)) return "video/quicktime";
    if (/\.webm$/.test(n) && (!t || t === "application/octet-stream" || t.indexOf("video/") === 0)) return "video/webm";
    return "";
  }
  function checkVideoPlays(file) {
    return new Promise(function (resolve, reject) {
      var url = URL.createObjectURL(file);
      var v = document.createElement("video");
      var done = false;
      var finish = function (ok) { if (done) return; done = true; clearTimeout(to); URL.revokeObjectURL(url); ok ? resolve() : reject(new Error("This browser could not play that video. Please use an MP4 (H.264), WebM or MOV video.")); };
      // Metadata alone is not enough: Chrome loads HEVC metadata and audio but decodes no picture (videoWidth stays 0).
      var to = setTimeout(function () { finish(v.videoWidth > 0); }, 8000);
      v.preload = "auto"; v.muted = true; v.playsInline = true;
      var check = function () { if (v.videoWidth > 0) finish(true); };
      v.onloadedmetadata = check; v.onloadeddata = check; v.onresize = check; v.ontimeupdate = check;
      try { var pp = v.play(); if (pp && pp.catch) pp.catch(function () {}); } catch (e) { /* ignore */ }
      v.onerror = function () { finish(false); };
      v.src = url;
    });
  }
  /* HEVC (iPhone H.265) support: detect the codec from the MP4/MOV boxes, keep the file when this
   * browser can play it, otherwise convert it to H.264/AAC MP4 in the browser (ffmpeg.wasm, lazy-loaded). */
  function hevcNamed(file) {
    var t = String(file.type || "").toLowerCase();
    var n = String(file.name || "").toLowerCase();
    return /\.(hevc|h265)$/.test(n) || t === "video/hevc" || t === "video/h265" || t === "video/x-hevc" || t === "video/x-h265";
  }
  function inspectContainer(file) {
    return file.slice(0, file.size).arrayBuffer().then(function (buf) {
      var u = new Uint8Array(buf), dv = new DataView(buf), info = { iso: false, qt: false, hevc: false };
      function tag(o) { return String.fromCharCode(u[o], u[o + 1], u[o + 2], u[o + 3]); }
      function walk(start, end, depth) {
        var o = start;
        while (o + 8 <= end) {
          var size = dv.getUint32(o), type = tag(o + 4), head = 8;
          if (size === 1) { if (o + 16 > end) return; var hi = dv.getUint32(o + 8); size = hi * 4294967296 + dv.getUint32(o + 12); head = 16; }
          else if (size === 0) size = end - o;
          if (size < head || o + size > end) return;
          if (depth === 0 && type === "ftyp") { info.iso = true; if (tag(o + head) === "qt  ") info.qt = true; }
          if (type === "hvc1" || type === "hev1" || type === "hvcC" || type === "dvh1" || type === "dvhe") info.hevc = true;
          if (depth < 6 && /^(moov|trak|mdia|minf|stbl)$/.test(type)) walk(o + head, o + size, depth + 1);
          else if (depth < 6 && type === "stsd") walk(o + head + 8, o + size, depth + 1);
          o += size;
        }
      }
      try { walk(0, u.length, 0); } catch (e) { /* not a container we can read */ }
      return info;
    }, function () { return { iso: false, qt: false, hevc: false }; });
  }
  var hevcWorker = null, hevcJobSeq = 0, hevcJobs = {};
  function convertHevc(file) {
    return file.arrayBuffer().then(function (buf) {
      return new Promise(function (resolve, reject) {
        if (!hevcWorker) {
          try { hevcWorker = new Worker("/assets/ffmpeg/hevc-worker.js"); }
          catch (e) { reject(e); return; }
          hevcWorker.onmessage = function (ev) {
            var job = hevcJobs[ev.data.id]; if (!job) return;
            delete hevcJobs[ev.data.id];
            if (ev.data.ok) job.resolve(new Blob([ev.data.buffer], { type: "video/mp4" }));
            else job.reject(new Error(ev.data.error || "convert failed"));
          };
          hevcWorker.onerror = function () {
            var jobs = hevcJobs; hevcJobs = {};
            try { hevcWorker.terminate(); } catch (e) { /* ignore */ }
            hevcWorker = null;
            Object.keys(jobs).forEach(function (k) { jobs[k].reject(new Error("converter failed to load")); });
          };
        }
        var id = ++hevcJobSeq;
        hevcJobs[id] = { resolve: resolve, reject: reject };
        hevcWorker.postMessage({ id: id, buffer: buf }, [buf]);
      });
    });
  }
  function handleVideo(file, seq) {
    var kind = videoKind(file);
    if (!file.size) { $("bsa-c-err").textContent = "That video file is empty. Please choose another video."; return; }
    fileBusy = true;
    $("bsa-drop-text").textContent = "Checking video…";
    function fail(msg) {
      if (seq !== fileSeq) return;
      fileBusy = false;
      $("bsa-drop-text").innerHTML = pendingVideo || pendingImg ? (pendingVideo ? "Video ready · click to replace" : "Image ready · click to replace") : DROP_TEXT;
      $("bsa-c-err").textContent = msg;
    }
    function ready(blob, type) {
      if (seq !== fileSeq) return;
      fileBusy = false;
      clearVideoPreview();
      pendingVideo = { blob: blob, type: type, name: String(file.name || ""), durationMs: 0 };
      (function (pv) { readVideoDurationMs(blob).then(function (ms) { if (ms > 0) pv.durationMs = ms; }); })(pendingVideo);
      pendingImg = "";
      $("bsa-thumb").hidden = true; $("bsa-thumb").removeAttribute("src");
      pendingVideoUrl = URL.createObjectURL(blob);
      var vt = $("bsa-vthumb");
      vt.muted = true; vt.loop = true; vt.playsInline = true;
      vt.src = pendingVideoUrl; vt.hidden = false;
      var p = vt.play(); if (p && p.catch) p.catch(function () {});
      $("bsa-drop-text").textContent = "Video ready · click to replace";
      $("bsa-c-err").textContent = "";
    }
    inspectContainer(file).then(function (info) {
      if (seq !== fileSeq) return;
      if (!kind) {
        if (!info.iso) { fail("That video format is not supported. Please choose an MP4, WebM or MOV video."); return; }
        kind = info.qt ? "video/quicktime" : "video/mp4";
      }
      checkVideoPlays(file).then(function () {
        ready(file.type === kind ? file : file.slice(0, file.size, kind), kind);
      }, function (err) {
        if (seq !== fileSeq) return;
        if (!info.hevc) { fail(err.message); return; }
        $("bsa-drop-text").textContent = "Converting iPhone HEVC video…";
        convertHevc(file).then(function (mp4) {
          if (seq !== fileSeq) return;
          checkVideoPlays(mp4).then(function () { ready(mp4, "video/mp4"); }, function () {
            fail("This iPhone HEVC video could not be converted. Please try an MP4 (H.264) video.");
          });
        }, function () {
          fail("This iPhone HEVC video could not be converted. Please try an MP4 (H.264) video.");
        });
      });
    });
  }
  function handleFile(file) {
    var seq = ++fileSeq;
    if (videoKind(file) || hevcNamed(file)) { handleVideo(file, seq); return; }
    if (/^video\//.test(String(file.type || "")) || /\.(avi|mkv|3gp|ogv|wmv|flv|mpeg|mpg)$/i.test(String(file.name || ""))) {
      $("bsa-c-err").textContent = "That video format is not supported. Please choose an MP4, WebM or MOV video.";
      return;
    }
    fileBusy = true;
    compress(file).then(function (d) {
      if (seq !== fileSeq) return;
      fileBusy = false;
      pendingImg = d;
      pendingVideo = null; clearVideoPreview();
      var t = $("bsa-thumb"); t.src = d; t.hidden = false;
      $("bsa-drop-text").textContent = "Image ready · click to replace";
      $("bsa-c-err").textContent = "";
    }, function (err) {
      if (seq !== fileSeq) return;
      fileBusy = false;
      $("bsa-c-err").textContent = /^video|image/i.test(err.message) || /image/i.test(err.message) ? "Please choose a PNG, JPG, WebP or SVG image, or an MP4, WebM or MOV video." : err.message;
    });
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
      claim: { brand: ad.brand, headline: ad.tagline, url: ad.url, accent: ad.accentKey, hasImage: !!ad.img, hasVideo: !!ad.videoKey }, previewUrl: ad.previewUrl };
  }

  $("bsa-ad-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var brand = clean($("bsa-c-brand").value, 40), headline = clean($("bsa-c-headline").value, 55);
    var rawUrl = String($("bsa-c-url").value || "").trim();
    if (rawUrl && !/^[a-z][a-z0-9+.-]*:/i.test(rawUrl)) rawUrl = "https://" + rawUrl;
    var url = safeUrl(rawUrl);
    // With an uploaded video or image, the text fields are optional: blanks get sensible fallbacks.
    var hasMedia = !!pendingVideo || !!pendingImg;
    var titleFromFile = !brand && !!pendingVideo;
    if (hasMedia) {
      if (!brand && pendingVideo) brand = clean(String(pendingVideo.name || "").replace(/\.[a-z0-9]+$/i, "").replace(/[_-]+/g, " "), 40);
      if (!brand) brand = "My Ad";
      if (!url && !rawUrl) url = SITE + "/";
      if (!ACCENTS[accentKey]) accentKey = "purple";
    }
    var err = "";
    if (S.banked <= 0) err = "No win or banked ad available. Spin to win a slot.";
    else if (!brand) err = "Enter your brand or project name.";
    else if (!headline && !hasMedia) err = "Enter a short ad headline.";
    else if (!url) err = rawUrl ? "Enter a valid destination URL, for example https://yourbrand.com" : "Enter a full destination URL starting with https://";
    else if (!ACCENTS[accentKey]) err = "Choose an accent colour.";
    if (!err && fileBusy) err = "Your upload is still being prepared. Please wait a moment and try again.";
    $("bsa-c-err").textContent = err;
    if (err) return;
    var ad = { id: "winner-" + Date.now(), kind: "winner", brand: brand, tagline: headline, url: url, accentKey: accentKey, accent: ACCENTS[accentKey], img: pendingImg, isNew: true };
    if (titleFromFile) ad.titleFromFile = true;
    ad.previewUrl = SITE + "/win-a-slot/?preview=" + encodePreview(ad);
    if (pendingVideo) {
      var vid = pendingVideo;
      var submitBtn = $("bsa-ad-form").querySelector("button[type=submit]");
      if (submitBtn) submitBtn.disabled = true;
      (vid.durationMs > 0 ? Promise.resolve(vid.durationMs) : readVideoDurationMs(vid.blob)).then(function (ms) {
        if (ms > 0) { vid.durationMs = ms; ad.durationMs = ms; }
        return idbPutVideo(ad.id, vid.blob);
      }).then(function () {
        return idbGetVideo(ad.id);
      }).then(function (saved) {
        if (!saved || !saved.size) throw new Error("not saved");
        ad.videoKey = ad.id; ad.videoType = vid.type;
        var ads = myAds(); ads.unshift(ad);
        var keep = ads.slice(0, 8);
        if (!lsSet("bs-billboard-my-ads", keep)) throw new Error("not saved");
        pruneUploadVideos(keep);
        if (submitBtn) submitBtn.disabled = false;
        finishLaunch(ad, brand, headline, url);
      }).catch(function () {
        if (submitBtn) submitBtn.disabled = false;
        idbDeleteVideo(ad.id);
        $("bsa-c-err").textContent = "Your video could not be saved on this device, so the ad was not launched. Free up storage or allow site storage, then try again, or launch with an image or the stock creative.";
      });
      return;
    }
    var ads = myAds(); ads.unshift(ad);
    var stored = lsSet("bs-billboard-my-ads", ads.slice(0, 8));
    if (!stored) { ad.img = ""; lsSet("bs-billboard-my-ads", ads.slice(0, 8).map(function (x) { return Object.assign({}, x, { img: "" }); })); }
    pruneUploadVideos(ads.slice(0, 8));
    finishLaunch(ad, brand, headline, url);
  });
  function finishLaunch(ad, brand, headline, url) {
    if (launchMode === "redeem") S.banked = Math.max(0, S.banked - 1); else S.unclaimed = Math.max(0, S.unclaimed - 1);
    save(); renderHud();
    lastAd = ad;
    renderBoard(ad.id);
    var board = $("bsa-board"); holdUntil = Date.now() + 9000; board.classList.add("is-paused"); setTimeout(function () {
      board.classList.remove("is-paused"); ad.isNew = false;
      var cur = pool[idx];
      if (cur && cur.id === ad.id && cur.videoKey && Number(cur.durationMs) >= 3000 && slotShownAt) syncProgress(currentRotateMs(), Date.now() - slotShownAt);
      else restartProgress();
    }, 9000);
    board.scrollIntoView({ behavior: "smooth", block: "nearest" });
    $("bsa-launch-form").hidden = true; $("bsa-launch-done").hidden = false;
    $("bsa-postx").href = "https://x.com/intent/post?text=" + encodeURIComponent("I won a free slot on BillboardSlots.com! " + brand + ": " + headline) + "&url=" + encodeURIComponent(ad.previewUrl);
    $("bsa-mail").href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Billboard slot claim: " + brand) + "&body=" + encodeURIComponent(
      ["Billboard slot claim", "", "Brand / project: " + brand, "Headline: " + headline, "Destination URL: " + url, "Accent colour: " + accentKey, "Preview link: " + ad.previewUrl].join("\n"));
    confetti(140);
    postWebhook(claimPacket(ad)).then(function (ok) { if (ok) $("bsa-launch-status").textContent = "Claim received by Billboard Slots."; });
    // reset form for next win
    pendingImg = ""; pendingVideo = null; clearVideoPreview(); $("bsa-thumb").hidden = true; $("bsa-file").value = "";
    $("bsa-drop-text").innerHTML = DROP_TEXT;
  }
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


  /* Homepage scroll lock: stay put at the top until Down is pressed. After that, normal scrolling;
     returning to the top locks again. Horizontal video swipes are left alone. */
  if (MODE === "home") {
    var htmlEl = document.documentElement;
    var homeLocked = false;
    var leftTop = false;
    function setHomeLock(on) {
      homeLocked = on;
      htmlEl.classList.toggle("bs-home-locked", on);
      if (document.body) document.body.classList.toggle("bs-home-locked", on);
    }
    function scrollTopNow() { return window.scrollY || htmlEl.scrollTop || 0; }
    var startLocked = scrollTopNow() <= 2 && !location.hash;
    setHomeLock(startLocked);
    if (!startLocked) leftTop = true;
    var downBtn = $("bsa-scroll-down");
    if (downBtn) downBtn.addEventListener("click", function () {
      leftTop = false;
      setHomeLock(false);
      var home = document.querySelector(".bs-arcade-home");
      var next = home && home.nextElementSibling;
      var top = next ? next.getBoundingClientRect().top + scrollTopNow() : window.innerHeight;
      window.scrollTo({ top: Math.max(0, Math.round(top)), behavior: "smooth" });
    });
    window.addEventListener("scroll", function () {
      var y = scrollTopNow();
      if (y > 24) leftTop = true;
      if (!homeLocked && leftTop && y <= 2) {
        leftTop = false;
        setHomeLock(true);
      }
    }, { passive: true });
    window.addEventListener("wheel", function (e) {
      if (!homeLocked) return;
      if (e.target && e.target.closest && e.target.closest(".bsa-dialog, .bsa-modal")) return;
      if (e.cancelable) e.preventDefault();
    }, { passive: false });
    var tX = 0, tY = 0;
    document.addEventListener("touchstart", function (e) {
      if (!e.touches || !e.touches[0]) return;
      tX = e.touches[0].clientX; tY = e.touches[0].clientY;
    }, { passive: true });
    document.addEventListener("touchmove", function (e) {
      if (!homeLocked || !e.touches || !e.touches[0]) return;
      if (e.target && e.target.closest && e.target.closest(".bsa-dialog, .bsa-modal")) return;
      var dx = e.touches[0].clientX - tX;
      var dy = e.touches[0].clientY - tY;
      if (Math.abs(dx) > Math.abs(dy)) return;
      if (e.cancelable) e.preventDefault();
    }, { passive: false });
    window.addEventListener("keydown", function (e) {
      if (!homeLocked) return;
      var k = e.key;
      if (k !== "ArrowDown" && k !== "ArrowUp" && k !== "PageDown" && k !== "PageUp" && k !== "Home" && k !== "End" && k !== " ") return;
      var t = e.target;
      var tag = t && t.tagName ? t.tagName : "";
      if (/^(INPUT|TEXTAREA|SELECT|BUTTON|A)$/.test(tag) || (t && t.isContentEditable)) return;
      if (e.cancelable) e.preventDefault();
    });
  }

  renderHud();
  renderGoal();
})();
