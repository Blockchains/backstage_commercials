/* Billboard Slots monetization: pricing estimator, campaign brief builder and creator slot listing builder.
 * Reads window.BS_MONETIZATION from /assets/monetization-config.js. */
(function () {
  "use strict";
  var C = window.BS_MONETIZATION || {};
  var FEE = typeof C.marketplaceFeePct === "number" ? C.marketplaceFeePct : 15;
  var EMAIL = C.contactEmail || "hello@billboardslots.com";
  var STRIPE = C.stripeLinks || {};
  var WEBHOOK = (C.webhookUrl || "").trim();

  function $(id) { return document.getElementById(id); }
  function num(el) {
    if (!el) return null;
    var v = String(el.value || "").trim().replace(/,/g, "");
    if (v === "") return null;
    var n = Number(v);
    return isFinite(n) && n >= 0 ? n : null;
  }
  function money(n) {
    if (n === null || n === undefined || !isFinite(n)) return "—";
    return "$" + n.toLocaleString("en-US", { maximumFractionDigits: 0 });
  }
  function setText(id, v) { var el = $(id); if (el) el.textContent = v; }
  function status(id, msg, err) {
    var el = $(id);
    if (!el) return;
    el.textContent = msg || "";
    el.classList.toggle("is-error", !!err);
  }
  function safeStripe(u) { return typeof u === "string" && /^https:\/\//i.test(u.trim()) ? u.trim() : ""; }

  function wireStripe() {
    document.querySelectorAll("[data-stripe]").forEach(function (a) {
      var url = safeStripe(STRIPE[a.getAttribute("data-stripe")]);
      if (url) { a.href = url; a.hidden = false; a.rel = "noopener"; }
      else { a.hidden = true; }
    });
  }
  document.querySelectorAll("[data-contact-email]").forEach(function (a) {
    a.textContent = EMAIL;
    if (a.tagName === "A") a.href = "mailto:" + EMAIL;
  });
  document.querySelectorAll("[data-fee-pct]").forEach(function (el) { el.textContent = FEE + "%"; });

  function download(name, text, type) {
    var blob = new Blob([text], { type: type || "application/json" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1500);
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var t = document.createElement("textarea");
      t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
      document.body.appendChild(t); t.select();
      try { document.execCommand("copy") ? resolve() : reject(new Error("copy failed")); } catch { reject(new Error("copy failed")); }
      t.remove();
    });
  }
  function store(key, obj) { try { localStorage.setItem(key, JSON.stringify(obj)); } catch { /* storage unavailable */ } }
  function load(key) { try { var s = localStorage.getItem(key); return s ? JSON.parse(s) : null; } catch { return null; } }

  function readFields(form, keys) {
    var out = {};
    keys.forEach(function (k) { var el = form.elements[k]; out[k] = el ? String(el.value || "").trim() : ""; });
    return out;
  }
  function writeFields(form, data) {
    if (!data) return;
    Object.keys(data).forEach(function (k) {
      var el = form.elements[k];
      if (el && typeof data[k] === "string") el.value = data[k];
    });
  }
  function queryFields(keys) {
    var q = new URLSearchParams(location.search), out = {}, any = false;
    keys.forEach(function (k) { if (q.has(k)) { out[k] = q.get(k); any = true; } });
    return any ? out : null;
  }
  function shareUrl(data) {
    var q = new URLSearchParams();
    Object.keys(data).forEach(function (k) { if (data[k]) q.set(k, data[k]); });
    var s = q.toString();
    return location.origin + location.pathname + (s ? "?" + s : "");
  }
  function postWebhook(payload) {
    return fetch(WEBHOOK, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(payload)
    }).then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r;
    });
  }
  function mailto(subject, body) {
    return "mailto:" + EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  }

  /* ---------------- Pricing: Campaign Cost & Reach Estimator ---------------- */
  function initPricing() {
    var creators = $("pe-creators"), slots = $("pe-slots"), views = $("pe-views"), cpm = $("pe-cpm");
    if (!creators) return;
    function calc() {
      var c = num(creators), s = num(slots), v = num(views), m = num(cpm);
      if (c === null || s === null || v === null || m === null) {
        ["pe-total-slots", "pe-reach", "pe-payout", "pe-fee", "pe-total"].forEach(function (id) { setText(id, "—"); });
        setText("pe-msg", "Enter all four values to see an estimate.");
        return;
      }
      var totalSlots = c * s;
      var payout = totalSlots * v / 1000 * m;
      var fee = payout * FEE / 100;
      setText("pe-total-slots", totalSlots.toLocaleString("en-US"));
      setText("pe-reach", (totalSlots * v).toLocaleString("en-US") + " views");
      setText("pe-payout", money(payout));
      setText("pe-fee", money(fee));
      setText("pe-total", money(payout + fee));
      setText("pe-msg", "Estimate uses your own CPM assumption. Final creator rates are agreed per booking.");
      var link = $("pe-book");
      if (link) {
        var q = new URLSearchParams({ creators: String(c), budget: String(Math.round(payout)) });
        link.href = "/book/?" + q.toString();
      }
    }
    [creators, slots, views, cpm].forEach(function (el) { el.addEventListener("input", calc); });
    calc();
  }

  /* ---------------- /book/: Campaign Brief Builder ---------------- */
  var BOOK_KEYS = ["role", "brand", "url", "email", "goal", "niche", "creators", "budget", "launch", "notes"];
  var BOOK_STORE = "bs-campaign-brief";

  function initBook() {
    var form = $("bk-form");
    if (!form) return;
    var saved = queryFields(BOOK_KEYS) || load(BOOK_STORE);
    writeFields(form, saved);

    function data() { return readFields(form, BOOK_KEYS); }
    function calc() {
      var d = data();
      var budget = num(form.elements.budget);
      var creators = num(form.elements.creators);
      store(BOOK_STORE, d);
      setText("bk-creators", creators === null ? "—" : creators.toLocaleString("en-US"));
      if (budget === null) {
        ["bk-payout", "bk-fee", "bk-total", "bk-per"].forEach(function (id) { setText(id, "—"); });
        setText("bk-msg", "Enter a creator budget to see the transparent fee breakdown.");
        return null;
      }
      var fee = budget * FEE / 100;
      setText("bk-payout", money(budget));
      setText("bk-fee", money(fee));
      setText("bk-total", money(budget + fee));
      setText("bk-per", creators ? money(budget / creators) : "—");
      setText("bk-msg", "Creator payout is the budget you enter. The " + FEE + "% platform fee is added on top.");
      return { budget: budget, fee: fee, total: budget + fee, creators: creators };
    }
    form.addEventListener("input", calc);
    form.addEventListener("change", calc);
    form.addEventListener("submit", function (e) { e.preventDefault(); });

    function label(sel, v) {
      var el = form.elements[sel];
      if (!el || !v) return v || "Not specified";
      var opt = el.querySelector('option[value="' + v.replace(/"/g, "") + '"]');
      return opt ? opt.textContent : v;
    }
    function briefLines(t) {
      var d = data();
      return [
        "Billboard Slots campaign brief",
        "",
        "Booking as: " + label("role", d.role),
        "Brand / agency: " + (d.brand || "Not specified"),
        "Brand URL: " + (d.url || "Not specified"),
        "Contact email: " + (d.email || "Not specified"),
        "Campaign goal: " + label("goal", d.goal),
        "Audience niche: " + label("niche", d.niche),
        "Number of creators: " + (d.creators || "Not specified"),
        "Target launch window: " + (d.launch || "Not specified"),
        "",
        "Creator payout estimate: " + (t ? money(t.budget) : "Not specified"),
        "Platform fee (" + FEE + "%): " + (t ? money(t.fee) : "Not specified"),
        "Total estimate: " + (t ? money(t.total) : "Not specified"),
        "",
        "Notes: " + (d.notes || "None"),
        "",
        "Brief link: " + shareUrl(d)
      ];
    }
    function payload(t) {
      var d = data();
      return {
        type: "campaign_brief",
        source: "https://billboardslots.com/book/",
        submittedAt: new Date().toISOString(),
        brief: d,
        estimate: t ? { creatorPayout: t.budget, platformFeePct: FEE, platformFee: Math.round(t.fee * 100) / 100, total: Math.round(t.total * 100) / 100, currency: C.currency || "USD" } : null
      };
    }
    function fillPrint(t) {
      var box = $("bk-print-lines");
      if (!box) return;
      box.textContent = "";
      briefLines(t).forEach(function (line) {
        var p = document.createElement("div");
        p.textContent = line || "\u00a0";
        box.appendChild(p);
      });
    }

    var emailBtn = $("bk-email-btn");
    function refreshEmail() {
      var t = calc();
      if (emailBtn) emailBtn.href = mailto("Billboard Slots campaign brief" + (data().brand ? ": " + data().brand : ""), briefLines(t).join("\n"));
    }
    form.addEventListener("input", refreshEmail);
    form.addEventListener("change", refreshEmail);

    $("bk-print").addEventListener("click", function () { fillPrint(calc()); window.print(); });
    $("bk-json").addEventListener("click", function () {
      download("billboard-slots-campaign-brief.json", JSON.stringify(payload(calc()), null, 2));
      status("bk-status", "JSON brief downloaded.");
    });
    $("bk-share").addEventListener("click", function () {
      var url = shareUrl(data());
      try { history.replaceState(null, "", url); } catch { /* ignore */ }
      copyText(url).then(function () { status("bk-status", "Shareable brief link copied."); },
        function () { status("bk-status", "Copy failed. Brief link: " + url, true); });
    });
    var send = $("bk-send");
    if (WEBHOOK && /^https:\/\//i.test(WEBHOOK)) {
      send.hidden = false;
      send.addEventListener("click", function () {
        var t = calc();
        send.disabled = true;
        status("bk-status", "Sending your brief…");
        postWebhook(payload(t)).then(function () {
          status("bk-status", "Brief received. The Billboard Slots team will reply by email.");
        }, function () {
          status("bk-status", "Could not send automatically. Use \"Send Booking Brief via Email\" instead.", true);
        }).then(function () { send.disabled = false; });
      });
    }
    calc();
    refreshEmail();
  }

  /* ---------------- /list-your-slot/: Creator listing builder ---------------- */
  var LIST_KEYS = ["name", "channel", "platform", "views", "niche", "slot", "email", "notes"];
  var LIST_STORE = "bs-creator-listing";

  function initList() {
    var form = $("ls-form");
    if (!form) return;
    var saved = queryFields(LIST_KEYS) || load(LIST_STORE);
    writeFields(form, saved);
    var P = C.creatorRatePlanning || {};
    var low = P.lowCpmPerThousandViews || 3, high = P.highCpmPerThousandViews || 8;

    function data() { return readFields(form, LIST_KEYS); }
    function label(sel, v) {
      var el = form.elements[sel];
      if (!el || !v) return "Not specified";
      var opt = el.querySelector('option[value="' + v.replace(/"/g, "") + '"]');
      return opt ? opt.textContent : v;
    }
    function range() {
      var views = num(form.elements.views);
      if (views === null || views === 0) return null;
      var sm = (P.slotTypeMultiplier || {})[form.elements.slot.value] || 1;
      var pm = (P.platformMultiplier || {})[form.elements.platform.value] || 1;
      var lo = views / 1000 * low * sm * pm;
      var hi = views / 1000 * high * sm * pm;
      return { low: lo, high: hi, netLow: lo * (1 - FEE / 100), netHigh: hi * (1 - FEE / 100) };
    }
    function calc() {
      var d = data();
      store(LIST_STORE, d);
      var r = range();
      setText("lc-name", d.name || "Your creator name");
      setText("lc-channel", d.channel || "Channel URL not set");
      setText("lc-platform", label("platform", d.platform));
      setText("lc-views", d.views ? Number(d.views.replace(/,/g, "")).toLocaleString("en-US") : "—");
      setText("lc-niche", label("niche", d.niche));
      setText("lc-slot", label("slot", d.slot));
      if (!r) {
        setText("ls-range", "—"); setText("ls-net", "—"); setText("lc-rate", "Add average views");
        setText("ls-msg", "Enter your average views per video to see a suggested rate range.");
        return null;
      }
      var txt = money(r.low) + " – " + money(r.high);
      setText("ls-range", txt);
      setText("ls-net", money(r.netLow) + " – " + money(r.netHigh));
      setText("lc-rate", txt + " per video");
      setText("ls-msg", "Illustrative planning range based on average views, platform and slot type. You set your own final rate.");
      return r;
    }
    form.addEventListener("input", calc);
    form.addEventListener("change", calc);
    form.addEventListener("submit", function (e) { e.preventDefault(); });

    function lines() {
      var d = data(), r = range();
      return [
        "Billboard Slots creator slot listing",
        "",
        "Creator: " + (d.name || "Not specified"),
        "Channel URL: " + (d.channel || "Not specified"),
        "Primary platform: " + label("platform", d.platform),
        "Average views per video: " + (d.views || "Not specified"),
        "Niche: " + label("niche", d.niche),
        "Background slot type: " + label("slot", d.slot),
        "Suggested rate range: " + (r ? money(r.low) + " - " + money(r.high) + " per video" : "Not calculated"),
        "Estimated payout after " + FEE + "% marketplace fee: " + (r ? money(r.netLow) + " - " + money(r.netHigh) : "Not calculated"),
        "Contact email: " + (d.email || "Not specified"),
        "",
        "Notes: " + (d.notes || "None"),
        "",
        "Listing link: " + shareUrl(d)
      ];
    }
    function payload() {
      var r = range();
      return {
        type: "creator_slot_listing",
        source: "https://billboardslots.com/list-your-slot/",
        submittedAt: new Date().toISOString(),
        listing: data(),
        suggestedRate: r ? { low: Math.round(r.low), high: Math.round(r.high), currency: C.currency || "USD" } : null
      };
    }
    var emailBtn = $("ls-email-btn");
    function refreshEmail() {
      if (emailBtn) emailBtn.href = mailto("Billboard Slots creator slot listing" + (data().name ? ": " + data().name : ""), lines().join("\n"));
    }
    form.addEventListener("input", refreshEmail);
    form.addEventListener("change", refreshEmail);

    $("ls-print").addEventListener("click", function () { calc(); window.print(); });
    $("ls-json").addEventListener("click", function () {
      download("billboard-slots-creator-listing.json", JSON.stringify(payload(), null, 2));
      status("ls-status", "Listing packet (JSON) downloaded.");
    });
    $("ls-share").addEventListener("click", function () {
      var url = shareUrl(data());
      try { history.replaceState(null, "", url); } catch { /* ignore */ }
      copyText(url).then(function () { status("ls-status", "Shareable listing link copied."); },
        function () { status("ls-status", "Copy failed. Listing link: " + url, true); });
    });
    var send = $("ls-send");
    if (WEBHOOK && /^https:\/\//i.test(WEBHOOK)) {
      send.hidden = false;
      send.addEventListener("click", function () {
        send.disabled = true;
        status("ls-status", "Sending your listing…");
        postWebhook(payload()).then(function () {
          status("ls-status", "Listing received. The Billboard Slots team will reply by email.");
        }, function () {
          status("ls-status", "Could not send automatically. Use \"Send Listing via Email\" instead.", true);
        }).then(function () { send.disabled = false; });
      });
    }
    calc();
    refreshEmail();
  }

  function boot() {
    wireStripe();
    initPricing();
    initBook();
    initList();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
