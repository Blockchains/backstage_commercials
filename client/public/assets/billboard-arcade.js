/* Billboard Slots: Live Clickable Billboard Wall + Spin to Win a Billboard Slot.
 * Free promotional arcade. No payment, no purchase and no real-money prizes. */
(function () {
  "use strict";
  var root = document.getElementById("bs-arcade");
  if (!root || root.getAttribute("data-ready")) return;
  root.setAttribute("data-ready", "1");
  var MODE = root.getAttribute("data-mode") || "full";
  var CFG = window.BS_MONETIZATION || {};
  var EMAIL = CFG.contactEmail || "hello@billboardslots.com";
  var WEBHOOK = String(CFG.webhookUrl || "").trim();
  var SITE = "https://billboardslots.com";
  var SYMBOLS = ["🎬", "📣", "⭐", "🚀", "💎", "🎯"];
  var ACCENTS = { purple: "#8E2FE3", pink: "#F02B9E", lime: "#C9F23A", orange: "#FFA62B" };
  var DAILY = 3, AD_BONUS = 2, AD_CAP = 3, SHARE_BONUS = 3;

  function lsGet(k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } }
  function lsSet(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } }
  function ssGet(k, d) { try { var v = sessionStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } }
  function ssSet(k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } }
  function today() { var d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function yesterday() { var d = new Date(Date.now() - 864e5); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function safeUrl(u) {
    try { var x = new URL(String(u || "").trim()); return x.protocol === "https:" && x.hostname.indexOf(".") > 0 ? x.href : ""; } catch { return ""; }
  }
  function clean(s, max) { return String(s || "").replace(/[<>]/g, "").trim().slice(0, max); }

  /* ---------- state ---------- */
  var S = lsGet("bs-spin-state", null) || {};
  function rollover() {
    var t = today();
    if (S.date !== t) {
      S.streak = S.lastSpinDay === yesterday() ? (S.streak || 0) : (S.lastSpinDay === t ? S.streak || 0 : 0);
      S.date = t; S.spins = DAILY; S.sharedToday = false;
      lsSet("bs-spin-state", S);
    }
    if (typeof S.spins !== "number") S.spins = DAILY;
    if (typeof S.streak !== "number") S.streak = 0;
    if (!S.ref) { S.ref = Math.random().toString(36).slice(2, 8); lsSet("bs-spin-state", S); }
  }
  rollover();

  /* ---------- markup ---------- */
  var wrap = el("div", "bsa");
  wrap.innerHTML =
    '<div class="bsa-head"><div>' +
      '<span class="bsa-kicker">Live Billboard Wall</span>' +
      '<h2 class="bsa-title">Spin to Win a Billboard Slot</h2>' +
      '<p class="bsa-sub">Click through the live billboard wall, then spin the free 3-reel machine. Line up three matching symbols to claim a free slot on this wall. Free promotional game: no payment and no purchase needed.</p>' +
    '</div>' + (MODE === "home" ? '<a class="bsa-full-link" href="/win-a-slot/">Open Full-Screen Game</a>' : '') + '</div>' +
    '<div class="bsa-layout">' +
      '<div><div class="bsa-wall" id="bsa-wall" data-testid="billboard-wall" aria-label="Clickable billboard slots"></div>' +
      '<p class="bsa-note">Showcase slots link to Billboard Slots pages and guides. Winner slots are added by players on their own device until reviewed for the public wall.</p></div>' +
      '<div class="bsa-machine" data-testid="spin-machine">' +
        '<h3>3-Reel Slot Machine</h3>' +
        '<p class="bsa-sub">3 free spins every day. Earn more by visiting wall slots or sharing.</p>' +
        '<div class="bsa-reels" aria-hidden="true"><div class="bsa-reel"><span>🎬</span></div><div class="bsa-reel"><span>📣</span></div><div class="bsa-reel"><span>⭐</span></div></div>' +
        '<div class="bsa-stats">' +
          '<div class="bsa-stat"><b id="bsa-spins" data-testid="spin-count">3</b><span>Spins left</span></div>' +
          '<div class="bsa-stat"><b id="bsa-streak">0</b><span>Day streak</span></div>' +
          '<div class="bsa-stat"><b id="bsa-reset">--:--:--</b><span>Next free spins</span></div>' +
        '</div>' +
        '<button type="button" class="bsa-btn bsa-spin" id="bsa-spin" data-testid="spin-button">SPIN</button>' +
        '<p class="bsa-result" id="bsa-result" role="status" aria-live="polite"></p>' +
        '<div class="bsa-row">' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-sound" aria-pressed="false">Sound: Off</button>' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-share">Share &amp; Get +3 Spins</button>' +
        '</div>' +
        '<div class="bsa-row"><button type="button" class="bsa-btn bsa-ghost" id="bsa-x">Share on X</button>' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-claim-open" hidden>Claim Your Free Slot</button></div>' +
        '<div class="bsa-earn"><div><b>+2</b><span>Bonus spins for each live wall slot you visit (up to 3 per session)</span></div>' +
          '<div><b>+3</b><span>Bonus spins once a day for sharing your referral link</span></div>' +
          '<div><b>3</b><span>Matching symbols: claim a free slot. 2 matching: +1 spin or priority booking</span></div></div>' +
        '<a class="bsa-book" href="/book/">Want a Guaranteed Pinned Slot Without Spinning? Book Now →</a>' +
      '</div>' +
    '</div>';
  root.appendChild(wrap);

  var modal = el("div", "bsa-modal");
  modal.hidden = true;
  modal.setAttribute("role", "dialog"); modal.setAttribute("aria-modal", "true"); modal.setAttribute("aria-labelledby", "bsa-claim-h");
  modal.innerHTML =
    '<div class="bsa-dialog">' +
      '<button type="button" class="bsa-close" id="bsa-close" aria-label="Close">×</button>' +
      '<div id="bsa-claim-form-wrap">' +
        '<h3 id="bsa-claim-h">Claim Your Free Billboard Slot</h3>' +
        '<p>Jackpot! Add your brand to the Live Billboard Wall.</p>' +
        '<form class="bsa-form" id="bsa-claim-form" novalidate>' +
          '<label>Brand or project name<input id="bsa-c-brand" name="brand" type="text" maxlength="40" placeholder="e.g. Your brand name" autocomplete="organization" /></label>' +
          '<label>1-line ad headline<input id="bsa-c-headline" name="headline" type="text" maxlength="90" placeholder="e.g. Handmade mugs for coffee lovers" /></label>' +
          '<label>Clickable destination URL<input id="bsa-c-url" name="url" type="url" inputmode="url" placeholder="https://yourbrand.com" /></label>' +
          '<label>Accent colour<select id="bsa-c-accent" name="accent"><option value="">Choose an accent colour</option><option value="purple">Purple</option><option value="pink">Pink</option><option value="lime">Lime</option><option value="orange">Orange</option></select></label>' +
          '<p class="bsa-err" id="bsa-c-err" role="alert"></p>' +
          '<button type="submit" class="bsa-btn bsa-spin">Place My Slot on the Wall</button>' +
        '</form>' +
      '</div>' +
      '<div id="bsa-claim-done" hidden>' +
        '<h3>Your slot is live on your wall</h3>' +
        '<p>Your clickable ad is now on the Billboard Wall on this device. Share your preview link so friends can see it.</p>' +
        '<div class="bsa-claim-actions">' +
          '<button type="button" class="bsa-btn bsa-spin" id="bsa-png">Download Winner Card (PNG)</button>' +
          '<a class="bsa-btn bsa-ghost" id="bsa-postx" href="#" target="_blank" rel="noopener noreferrer">Post Win on X</a>' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-preview">Copy Shareable Preview Link</button>' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-send" hidden>Submit Claim to Billboard Slots</button>' +
          '<a class="bsa-btn bsa-ghost" id="bsa-mail" href="#">Send Claim via Email</a>' +
          '<button type="button" class="bsa-btn bsa-ghost" id="bsa-json">Download JSON Claim Packet</button>' +
          '<a class="bsa-book" href="/book/">Want a Guaranteed Pinned Slot Without Spinning? Book Now →</a>' +
        '</div>' +
        '<p class="bsa-status" id="bsa-claim-status" role="status" aria-live="polite"></p>' +
      '</div>' +
    '</div>';
  document.body.appendChild(modal);
  var canvas = el("canvas", "bsa-canvas"); canvas.hidden = true; document.body.appendChild(canvas);

  var $ = function (id) { return document.getElementById(id); };
  var wall = $("bsa-wall");

  /* ---------- wall ---------- */
  var baseSlots = [];
  function clicks() { return lsGet("bs-wall-clicks", {}) || {}; }
  function mySlots() { return lsGet("bs-wall-my-slots", []) || []; }

  function previewFromUrl() {
    var q = new URLSearchParams(location.search).get("preview");
    if (!q) return null;
    try {
      var d = JSON.parse(decodeURIComponent(escape(atob(q.replace(/-/g, "+").replace(/_/g, "/")))));
      var url = safeUrl(d.u);
      if (!url || !d.b) return null;
      return { id: "preview", kind: "winner", badge: "Winner Slot", brand: clean(d.b, 40), pitch: clean(d.h, 90), url: url, accent: ACCENTS[d.a] || ACCENTS.purple };
    } catch { return null; }
  }

  function tile(slot) {
    var url = safeUrl(slot.url);
    if (!url) return null;
    var a = el("a", "bsa-slot" + (slot.kind === "open" ? " is-open" : "") + (slot.kind === "winner" ? " is-winner" : ""));
    a.href = url; a.target = "_blank"; a.rel = "noopener noreferrer";
    a.setAttribute("data-slot-id", slot.id);
    a.style.setProperty("--a", ACCENTS[slot.accent] || (/^#[0-9a-f]{6}$/i.test(slot.accent || "") ? slot.accent : ACCENTS.purple));
    a.appendChild(el("span", "bsa-badge", slot.badge || "Showcase"));
    a.appendChild(el("span", "bsa-brand", slot.brand));
    a.appendChild(el("span", "bsa-pitch", slot.pitch));
    var meta = el("span", "bsa-meta");
    var dom = ""; try { dom = new URL(url).hostname.replace(/^www\./, ""); } catch { dom = ""; }
    meta.appendChild(el("span", "", dom));
    var c = el("span", "bsa-clicks", "");
    c.setAttribute("data-clicks-for", slot.id);
    meta.appendChild(c);
    a.appendChild(meta);
    a.addEventListener("click", function () { onSlotClick(slot); });
    return a;
  }

  function renderClicks() {
    var c = clicks();
    wall.querySelectorAll("[data-clicks-for]").forEach(function (n) {
      var v = c[n.getAttribute("data-clicks-for")] || 0;
      n.textContent = v ? v + (v === 1 ? " click" : " clicks") : "";
    });
  }

  function renderWall() {
    wall.textContent = "";
    var list = [];
    var pv = previewFromUrl();
    if (pv) list.push(pv);
    mySlots().forEach(function (m) { if (!pv || m.url !== pv.url || m.brand !== pv.brand) list.push(m); });
    list = list.concat(baseSlots);
    list.forEach(function (s) { var t = tile(s); if (t) wall.appendChild(t); });
    renderClicks();
  }

  function onSlotClick(slot) {
    var c = clicks(); c[slot.id] = (c[slot.id] || 0) + 1; lsSet("bs-wall-clicks", c); renderClicks();
    try {
      fetch("https://abacus.jasoncameron.dev/hit/billboardslots.com/wall-" + encodeURIComponent(slot.id), { method: "GET", keepalive: true }).catch(function () {});
    } catch { /* counter optional */ }
    if (slot.kind === "showcase") {
      var rewarded = ssGet("bs-ad-bonus-session", []) || [];
      if (rewarded.indexOf(slot.id) === -1 && rewarded.length < AD_CAP) {
        rewarded.push(slot.id); ssSet("bs-ad-bonus-session", rewarded);
        addSpins(AD_BONUS);
        result("+" + AD_BONUS + " bonus spins for visiting a live wall slot.", true);
      }
    }
  }

  fetch("/data/billboard-slots.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (d) {
    baseSlots = Array.isArray(d.slots) ? d.slots : [];
    renderWall();
  }).catch(function () { renderWall(); });
  renderWall();

  /* ---------- sound ---------- */
  var soundOn = lsGet("bs-spin-sound", false) === true;
  var actx = null;
  function tone(freq, dur, type, when) {
    if (!soundOn) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      var t0 = actx.currentTime + (when || 0);
      var o = actx.createOscillator(), g = actx.createGain();
      o.type = type || "square"; o.frequency.setValueAtTime(freq, t0);
      g.gain.setValueAtTime(0.0001, t0); g.gain.exponentialRampToValueAtTime(0.12, t0 + 0.01); g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
      o.connect(g); g.connect(actx.destination); o.start(t0); o.stop(t0 + dur + 0.02);
    } catch { /* audio unavailable */ }
  }
  function soundLabel() { var b = $("bsa-sound"); b.textContent = soundOn ? "Sound: On" : "Sound: Off"; b.setAttribute("aria-pressed", soundOn ? "true" : "false"); }
  soundLabel();
  $("bsa-sound").addEventListener("click", function () { soundOn = !soundOn; lsSet("bs-spin-sound", soundOn); soundLabel(); tone(660, 0.08); });

  /* ---------- spins ---------- */
  function addSpins(n) { rollover(); S.spins += n; lsSet("bs-spin-state", S); renderStats(); }
  function renderStats() {
    $("bsa-spins").textContent = String(S.spins);
    $("bsa-streak").textContent = String(S.streak || 0);
    $("bsa-spin").disabled = spinning || S.spins <= 0;
  }
  function tickCountdown() {
    rollover();
    var now = new Date(), next = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1, 0, 0, 0);
    var s = Math.max(0, Math.floor((next - now) / 1000));
    var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), ss = s % 60;
    $("bsa-reset").textContent = String(h).padStart(2, "0") + ":" + String(m).padStart(2, "0") + ":" + String(ss).padStart(2, "0");
    renderStats();
  }
  setInterval(tickCountdown, 1000);
  function result(msg, win) { var r = $("bsa-result"); r.textContent = msg; r.classList.toggle("is-win", !!win); }

  var spinning = false;
  var reels = wrap.querySelectorAll(".bsa-reel");
  function rand() {
    if (window.crypto && crypto.getRandomValues) { var a = new Uint32Array(1); crypto.getRandomValues(a); return a[0] / 4294967296; }
    return Math.random();
  }
  function pickOutcome() {
    var r = rand();
    if (r < 1 / 6) { var s = SYMBOLS[Math.floor(rand() * SYMBOLS.length)]; return { kind: "jackpot", reels: [s, s, s] }; }
    if (r < 1 / 6 + 0.4) {
      var a = Math.floor(rand() * SYMBOLS.length), b;
      do { b = Math.floor(rand() * SYMBOLS.length); } while (b === a);
      var pair = [SYMBOLS[a], SYMBOLS[a], SYMBOLS[b]];
      for (var i = 2; i > 0; i--) { var j = Math.floor(rand() * (i + 1)); var t = pair[i]; pair[i] = pair[j]; pair[j] = t; }
      return { kind: "mini", reels: pair };
    }
    var x, y, z;
    do { x = Math.floor(rand() * 6); y = Math.floor(rand() * 6); z = Math.floor(rand() * 6); } while (x === y || y === z || x === z);
    return { kind: "none", reels: [SYMBOLS[x], SYMBOLS[y], SYMBOLS[z]] };
  }

  function spin() {
    rollover();
    if (spinning || S.spins <= 0) { if (S.spins <= 0) result("No spins left. Visit wall slots, share, or come back after the daily reset."); return; }
    spinning = true;
    S.spins -= 1;
    if (S.lastSpinDay !== today()) { S.streak = S.lastSpinDay === yesterday() ? (S.streak || 0) + 1 : 1; S.lastSpinDay = today(); }
    lsSet("bs-spin-state", S);
    renderStats();
    result("Spinning…");
    var outcome = pickOutcome();
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var timers = [];
    reels.forEach(function (reel, i) {
      reel.classList.add("is-spinning"); reel.classList.remove("is-stop");
      var span = reel.firstChild;
      var iv = setInterval(function () { span.textContent = SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)]; tone(420 + i * 60, 0.03, "square"); }, 80);
      timers.push(iv);
      setTimeout(function () {
        clearInterval(iv);
        reel.classList.remove("is-spinning"); reel.classList.add("is-stop");
        span.textContent = outcome.reels[i];
        tone(520, 0.09, "triangle");
        if (i === 2) finish(outcome);
      }, reduce ? 200 + i * 100 : 900 + i * 550);
    });
  }

  function finish(outcome) {
    spinning = false;
    if (outcome.kind === "jackpot") {
      S.jackpots = (S.jackpots || 0) + 1; S.unclaimed = (S.unclaimed || 0) + 1; lsSet("bs-spin-state", S);
      result("JACKPOT! Three matching symbols. Claim your free billboard slot.", true);
      [523, 659, 784, 1046].forEach(function (f, i) { tone(f, 0.18, "triangle", i * 0.12); });
      confetti();
      $("bsa-claim-open").hidden = false;
      openClaim();
    } else if (outcome.kind === "mini") {
      if (rand() < 0.5) { S.spins += 1; lsSet("bs-spin-state", S); result("Two matching symbols! +1 bonus spin.", true); }
      else { result("Two matching symbols! Priority booking unlocked: use Book Now below.", true); }
      tone(700, 0.12, "triangle");
    } else {
      result(S.spins > 0 ? "No match this time. Spin again!" : "No match this time. Earn more spins or come back tomorrow.");
    }
    renderStats();
    if (S.unclaimed > 0) $("bsa-claim-open").hidden = false;
  }
  $("bsa-spin").addEventListener("click", spin);
  if (S.unclaimed > 0) $("bsa-claim-open").hidden = false;

  /* ---------- confetti ---------- */
  function confetti() {
    var ctx = canvas.getContext("2d"); if (!ctx) return;
    canvas.hidden = false;
    var W = canvas.width = window.innerWidth, H = canvas.height = window.innerHeight;
    var colors = ["#8E2FE3", "#F02B9E", "#C9F23A", "#FFA62B", "#ffffff"];
    var parts = [];
    for (var i = 0; i < 160; i++) parts.push({ x: W / 2 + (Math.random() - .5) * W * .4, y: H * .35, vx: (Math.random() - .5) * 14, vy: -Math.random() * 14 - 4, s: 5 + Math.random() * 7, c: colors[i % colors.length], r: Math.random() * Math.PI, vr: (Math.random() - .5) * .3 });
    var start = Date.now();
    (function frame() {
      ctx.clearRect(0, 0, W, H);
      parts.forEach(function (p) { p.vy += 0.35; p.x += p.vx; p.y += p.vy; p.r += p.vr; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.r); ctx.fillStyle = p.c; ctx.fillRect(-p.s / 2, -p.s / 2, p.s, p.s * .6); ctx.restore(); });
      if (Date.now() - start < 2600) requestAnimationFrame(frame); else { ctx.clearRect(0, 0, W, H); canvas.hidden = true; }
    })();
  }

  /* ---------- sharing ---------- */
  function refLink() { return SITE + "/win-a-slot/?ref=" + encodeURIComponent(S.ref); }
  function rewardShare() {
    rollover();
    if (!S.sharedToday) { S.sharedToday = true; S.spins += SHARE_BONUS; lsSet("bs-spin-state", S); renderStats(); result("+" + SHARE_BONUS + " bonus spins for sharing. Thanks!", true); }
    else result("Referral link ready. Today's share bonus is already claimed.");
  }
  function copy(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return Promise.reject(new Error("clipboard unavailable"));
  }
  $("bsa-share").addEventListener("click", function () {
    var link = refLink();
    var done = function () { rewardShare(); };
    if (navigator.share) navigator.share({ title: "Spin to Win a Billboard Slot", text: "Spin the free Billboard Slots machine for a chance to win a free billboard slot.", url: link }).then(done, function () {});
    else copy(link).then(function () { done(); result(($("bsa-result").textContent || "") + " Link copied."); }, function () { window.prompt("Copy your referral link", link); done(); });
  });
  $("bsa-x").addEventListener("click", function () {
    var u = "https://x.com/intent/post?text=" + encodeURIComponent("I'm spinning to win a free billboard slot on Billboard Slots.") + "&url=" + encodeURIComponent(refLink());
    window.open(u, "_blank", "noopener,noreferrer");
    rewardShare();
  });

  /* referral visit tracking (local only) */
  (function () {
    var ref = new URLSearchParams(location.search).get("ref");
    if (ref && /^[a-z0-9]{1,16}$/i.test(ref)) lsSet("bs-referred-by", ref);
  })();

  /* ---------- claim ---------- */
  var claim = null;
  function openClaim() { modal.hidden = false; $("bsa-claim-form-wrap").hidden = false; $("bsa-claim-done").hidden = true; setTimeout(function () { $("bsa-c-brand").focus(); }, 30); }
  function closeClaim() { modal.hidden = true; }
  $("bsa-claim-open").addEventListener("click", openClaim);
  $("bsa-close").addEventListener("click", closeClaim);
  modal.addEventListener("click", function (e) { if (e.target === modal) closeClaim(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !modal.hidden) closeClaim(); });

  function encodePreview(c) {
    var s = JSON.stringify({ b: c.brand, h: c.pitch, u: c.url, a: c.accentKey });
    return btoa(unescape(encodeURIComponent(s))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function claimPacket() {
    return { type: "free_slot_claim", source: SITE + "/win-a-slot/", submittedAt: new Date().toISOString(), claim: claim, previewUrl: claim ? claim.previewUrl : "" };
  }
  $("bsa-claim-form").addEventListener("submit", function (e) {
    e.preventDefault();
    var brand = clean($("bsa-c-brand").value, 40), headline = clean($("bsa-c-headline").value, 90), url = safeUrl($("bsa-c-url").value), accentKey = $("bsa-c-accent").value;
    var err = "";
    if (!brand) err = "Enter your brand or project name.";
    else if (!headline) err = "Enter a 1-line ad headline.";
    else if (!url) err = "Enter a full destination URL starting with https://";
    else if (!ACCENTS[accentKey]) err = "Choose an accent colour.";
    $("bsa-c-err").textContent = err;
    if (err) return;
    claim = { id: "winner-" + Date.now(), kind: "winner", badge: "Winner Slot", brand: brand, pitch: headline, url: url, accentKey: accentKey, accent: ACCENTS[accentKey] };
    claim.previewUrl = SITE + "/win-a-slot/?preview=" + encodePreview(claim);
    var mine = mySlots(); mine.unshift(claim); lsSet("bs-wall-my-slots", mine.slice(0, 6));
    S.unclaimed = Math.max(0, (S.unclaimed || 1) - 1); lsSet("bs-spin-state", S);
    if (S.unclaimed <= 0) $("bsa-claim-open").hidden = true;
    renderWall();
    $("bsa-claim-form-wrap").hidden = true; $("bsa-claim-done").hidden = false;
    $("bsa-postx").href = "https://x.com/intent/post?text=" + encodeURIComponent("I won a free slot on BillboardSlots.com! " + brand + ": " + headline) + "&url=" + encodeURIComponent(claim.previewUrl);
    $("bsa-mail").href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Free billboard slot claim: " + brand) + "&body=" + encodeURIComponent(
      ["Free billboard slot claim", "", "Brand / project: " + brand, "Headline: " + headline, "Destination URL: " + url, "Accent colour: " + accentKey, "Preview link: " + claim.previewUrl].join("\n"));
    if (/^https:\/\//i.test(WEBHOOK)) $("bsa-send").hidden = false;
    confetti();
    if (WEBHOOK && /^https:\/\//i.test(WEBHOOK)) submitClaim();
  });
  function setStatus(m) { $("bsa-claim-status").textContent = m; }
  function submitClaim() {
    setStatus("Submitting your claim…");
    fetch(WEBHOOK, { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(claimPacket()) })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); setStatus("Claim received. The Billboard Slots team will review it for the public wall."); })
      .catch(function () { setStatus("Could not submit automatically. Use Send Claim via Email instead."); });
  }
  $("bsa-send").addEventListener("click", submitClaim);
  $("bsa-preview").addEventListener("click", function () {
    if (!claim) return;
    copy(claim.previewUrl).then(function () { setStatus("Preview link copied."); }, function () { window.prompt("Copy your preview link", claim.previewUrl); });
  });
  $("bsa-json").addEventListener("click", function () {
    if (!claim) return;
    var blob = new Blob([JSON.stringify(claimPacket(), null, 2)], { type: "application/json" });
    var a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "billboard-slots-free-slot-claim.json";
    document.body.appendChild(a); a.click(); a.remove();
    setStatus("JSON claim packet downloaded.");
  });
  $("bsa-png").addEventListener("click", function () {
    if (!claim) return;
    var c = document.createElement("canvas"); c.width = 1200; c.height = 630;
    var x = c.getContext("2d");
    var g = x.createLinearGradient(0, 0, 1200, 630); g.addColorStop(0, "#140a22"); g.addColorStop(.55, "#3b1466"); g.addColorStop(1, "#8E2FE3");
    x.fillStyle = g; x.fillRect(0, 0, 1200, 630);
    x.fillStyle = claim.accent; x.fillRect(0, 600, 1200, 30);
    x.fillStyle = "#C9F23A"; x.font = "700 30px Inter, sans-serif"; x.fillText("JACKPOT WINNER", 80, 120);
    x.fillStyle = "#ffffff"; x.font = "600 72px Fredoka, Inter, sans-serif"; x.fillText("I Won a Free Slot on", 80, 220); x.fillText("BillboardSlots.com!", 80, 300);
    x.fillStyle = "rgba(255,255,255,.10)"; x.fillRect(80, 350, 1040, 180);
    x.fillStyle = claim.accent; x.fillRect(80, 350, 10, 180);
    x.fillStyle = "#ffffff"; x.font = "600 46px Fredoka, Inter, sans-serif"; x.fillText(claim.brand.slice(0, 36), 120, 420);
    x.font = "400 30px Inter, sans-serif"; x.fillStyle = "#eadcf7"; x.fillText(claim.pitch.slice(0, 60), 120, 470);
    var dom = ""; try { dom = new URL(claim.url).hostname.replace(/^www\./, ""); } catch { dom = ""; }
    x.fillStyle = "#C9F23A"; x.font = "700 26px Inter, sans-serif"; x.fillText(dom, 120, 512);
    x.fillStyle = "#ffffff"; x.font = "600 24px Inter, sans-serif"; x.fillText("billboardslots.com/win-a-slot/", 80, 575);
    c.toBlob(function (b) {
      var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = "billboard-slots-winner-card.png";
      document.body.appendChild(a); a.click(); a.remove();
      setStatus("Winner card downloaded.");
    }, "image/png");
  });

  tickCountdown();
})();
