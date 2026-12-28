import { useState, useRef, useCallback, useEffect } from "react";
import {
  Film, Package, X, ShoppingCart, Search, CheckCircle2, Loader2, Sparkles, Mic, MicOff, Download,
  ArrowRight, ScanSearch, Wand2, Clapperboard, MonitorSmartphone, ShieldCheck, ShoppingBag, MoveHorizontal,
} from "lucide-react";
import {
  BASE, runPipeline, getStoredKey, storeKey, shoppingSearchUrl, safeHttpUrl, identifyObject,
} from "./pipeline";


const SHOP_LABEL = "Shop";

function KeySettings({ apiKey, setApiKey }) {
  const [draft, setDraft] = useState(apiKey);
  const save = () => { const k = draft.trim(); storeKey(k); setApiKey(k); };
  return (
    <details className="key-panel" data-testid="key-panel">
      <summary>xAI API key (optional)</summary>
      <div className="key-row">
        <input type="password" placeholder="xai-..." value={draft} onChange={(e) => setDraft(e.target.value)} aria-label="xAI API key" autoComplete="off" data-testid="key-input" />
        <button type="button" onClick={save} data-testid="key-save">Save</button>
        <button type="button" onClick={() => { setDraft(""); storeKey(""); setApiKey(""); }}>Clear</button>
      </div>
      <div className="key-note">
        Used for placement, critic review and blending.
        Without a key, Billboard Slots uses built-in placement and compositing that always works.
      </div>
      <span className="mode-badge" data-testid="mode-badge">{apiKey ? "Mode: xAI vision + image blending" : "Mode: no-key built-in placement"}</span>
    </details>
  );
}

function DropZone({ icon: DropIcon, label, hint, accept, file, onFile, mimePrefix }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const handleDrop = useCallback((e) => {
    e.preventDefault(); setDragging(false);
    const f = e.dataTransfer.files[0];
    if (f) onFile(f);
  }, [onFile]);
  return (
    <div
      className={`drop-zone ${dragging ? "dragging" : ""} ${file ? "has-file" : ""}`}
      onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
      onClick={() => !file && inputRef.current?.click()}
    >
      {file ? (
        <>
          {mimePrefix === "image/" ? (
            <img src={URL.createObjectURL(file)} alt="" className="drop-preview" />
          ) : (
            <video src={URL.createObjectURL(file)} className="drop-preview" muted />
          )}
          <div className="drop-filename">{file.name}</div>
          <button className="drop-remove" aria-label="Remove file" onClick={(e) => { e.stopPropagation(); onFile(null); }}>
            <X size={14} />
          </button>
        </>
      ) : (
        <>
          <DropIcon className="drop-icon" />
          <div className="drop-label">{label}</div>
          <div className="drop-hint">{hint}</div>
        </>
      )}
      <input ref={inputRef} type="file" accept={accept} onChange={(e) => e.target.files[0] && onFile(e.target.files[0])} style={{ display: "none" }} data-testid={mimePrefix === "image/" ? "product-input" : "video-input"} />
    </div>
  );
}

async function fetchAsFile(path, name) {
  const res = await fetch(BASE + path);
  const blob = await res.blob();
  return new File([blob], name, { type: blob.type });
}

function UploadPage({ onRun, onSampleDemo, apiKey, setApiKey, error }) {
  const [videoFile, setVideoFile] = useState(null);
  const [productImg, setProductImg] = useState(null);
  const [productName, setProductName] = useState("");
  const [productPrice, setProductPrice] = useState("");
  const [productDesc, setProductDesc] = useState("");
  const [productUrl, setProductUrl] = useState("");
  const [localError, setLocalError] = useState("");
  const canRender = videoFile && productImg && productName.trim();

  const useSample = async () => {
    setVideoFile(await fetchAsFile("samples/sample_clip.mp4", "sample_clip.mp4"));
    setProductImg(await fetchAsFile("samples/sample_product.png", "sample_product.png"));
    setProductName("AURA Bottle");
    setProductDesc("frosted sage-green AURA water bottle");
  };

  const handleRender = () => {
    const url = productUrl.trim() ? safeHttpUrl(productUrl.trim()) : "";
    if (productUrl.trim() && !url) { setLocalError("Product page URL must start with http:// or https://"); return; }
    onRun({ videoFile, productFile: productImg, productName: productName.trim(), productDesc: productDesc.trim() || productName.trim(), productPrice, productUrl: url, productImage: URL.createObjectURL(productImg) });
  };

  return (
    <div className="page" id="try">
      <div className="card">
        <h2 className="card-title">Place a brand product in your video</h2>
        <p className="card-subtitle">Upload one of your videos and the brand's product image. Billboard Slots picks a stable scene and places the product.</p>

        <div className="drop-grid">
          <DropZone icon={Film} label="Drop your video here" hint="MP4, MOV, WebM" accept="video/*" file={videoFile} onFile={setVideoFile} mimePrefix="video/" />
          <DropZone icon={Package} label="Drop product image" hint="PNG with transparency works best" accept="image/*" file={productImg} onFile={setProductImg} mimePrefix="image/" />
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Product name</label>
            <input placeholder="e.g. Wooden Coffee Table" value={productName} onChange={(e) => setProductName(e.target.value)} />
          </div>
          <div className="form-group">
            <label>Price (optional)</label>
            <input placeholder="e.g. $249.99" value={productPrice} onChange={(e) => setProductPrice(e.target.value)} />
          </div>
        </div>

        <div className="form-group" style={{ marginBottom: 16 }}>
          <label>Product page URL (optional)</label>
          <input type="url" placeholder="https://your-shop.example/product" value={productUrl} onChange={(e) => setProductUrl(e.target.value)} data-testid="product-url" />
        </div>

        <div className="form-group">
          <label>Description (optional)</label>
          <textarea placeholder="Describe the product for AI placement..." value={productDesc} onChange={(e) => setProductDesc(e.target.value)} />
        </div>

        {(localError || error) && <div className="error-msg">{localError || error}</div>}

        <button className="btn-primary" disabled={!canRender} onClick={handleRender} data-testid="render-btn">
          <Sparkles size={18} />
          Place Brand into My Video
        </button>

        <div className="sample-row">
          <button type="button" onClick={useSample} data-testid="load-sample">Load sample clip</button>
          <button type="button" onClick={onSampleDemo} data-testid="sample-demo">View sample result</button>
        </div>

        <KeySettings apiKey={apiKey} setApiKey={setApiKey} />
      </div>
    </div>
  );
}

const STEPS = [
  ["analyzing", "Analysing scene structure"],
  ["extracting", "Extracting the placement frame"],
  ["placing", "Positioning and blending the product"],
  ["rendering", "Rendering output video"],
];

function ProcessingPage({ status }) {
  const idx = Math.max(0, STEPS.findIndex(([k]) => k === status.status));
  return (
    <div className="page">
      <div className="card" style={{ maxWidth: 520 }}>
        <div className="processing">
          <div className="processing-icon">
            <Loader2 size={48} style={{ color: "#8e2fe3", animation: "spin 1.5s linear infinite" }} />
          </div>
          <h2>Processing your video</h2>
          <p>{status.message || "Placing your product into the scene."}</p>
          <div className="progress-track">
            <div className="progress-fill" style={{ width: `${status.progress || 0}%` }} />
          </div>
          <div className="step-list">
            {STEPS.map(([k, label], i) => (
              <div key={k} className={`step ${i < idx ? "done" : i === idx ? "active" : ""}`}>
                {i < idx ? <CheckCircle2 className="step-icon" /> :
                 i === idx ? <Loader2 size={16} className="step-icon" style={{ animation: "spin 1s linear infinite" }} /> :
                 <div className="step-icon" />}
                {label}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function SceneProductOverlay({ productInfo, shopUrl, remainingRatio }) {
  const open = () => window.open(shopUrl, "_blank", "noopener,noreferrer");
  return (
    <div className="scene-overlay" data-testid="scene-overlay" onClick={open} role="button" tabIndex={0}
      onKeyDown={(e) => { if (e.key === "Enter") open(); }}>
      {productInfo.productImage && <img className="scene-overlay-img" src={productInfo.productImage} alt="" />}
      <div className="scene-overlay-body">
        <div className="scene-overlay-title">{productInfo.productName}</div>
        {productInfo.productPrice && <div className="scene-overlay-price">{productInfo.productPrice}</div>}
        <div className="scene-overlay-cta shop">{SHOP_LABEL}</div>
      </div>
      <div className="scene-overlay-bar" style={{ width: `${Math.max(0, Math.min(1, remainingRatio)) * 100}%` }} />
    </div>
  );
}

function PipelineDetails({ result }) {
  const shot = result.shot || {};
  const trace = result.placement_trace || [];
  return (
    <details className="pipeline-details">
      <summary>How this placement was made</summary>
      <div className="pd-section">
        <div className="links-title">Scene and shot selection</div>
        {(shot.explanations || []).map((e, i) => <div key={i} className="pd-text">{e}</div>)}
      </div>
      <div className="pd-section">
        <div className="links-title">Placement ({result.placement_source === "llm" ? "xAI vision" : "built-in heuristic"})</div>
        <ul className="pd-list">
          {trace.map((t) => (
            <li key={t.iteration}>
              Attempt {t.iteration + 1}: box x={Number(t.bbox.x).toFixed(2)}, y={Number(t.bbox.y).toFixed(2)}, w={Number(t.bbox.width).toFixed(2)}, h={Number(t.bbox.height).toFixed(2)}{" "}
              <span className={t.approved ? "pd-ok" : "pd-bad"}>{t.approved ? "approved" : "rejected"}</span>
              {t.reason ? " — " + t.reason : ""}
            </li>
          ))}
        </ul>
      </div>
      <div className="pd-section">
        <div className="links-title">Blending</div>
        <div className="pd-text">{result.blend_backend === "xai" ? "xAI image editing, composited back inside the placement area." : "Alpha composite of the product image with a soft contact shadow."}</div>
        <div className="pd-frames">
          {result.background_url && <figure><img src={result.background_url} alt="Original frame" /><figcaption>Original frame</figcaption></figure>}
          {result.bbox_image_url && <figure><img src={result.bbox_image_url} alt="Placement box" /><figcaption>Placement box</figcaption></figure>}
          {result.placed_image_url && <figure><img src={result.placed_image_url} alt="Product placed" /><figcaption>Product placed</figcaption></figure>}
        </div>
      </div>
    </details>
  );
}

function ResultPage({ result, productInfo, apiKey, onReset }) {
  const videoRef = useRef(null);
  const [time, setTime] = useState(0);
  const [links, setLinks] = useState([]);
  const [similarLinks, setSimilarLinks] = useState([]);
  const [query, setQuery] = useState("");
  const [listening, setListening] = useState(false);
  const [busy, setBusy] = useState(false);
  const [toast, setToast] = useState("");
  const showToast = (m) => { setToast(m); setTimeout(() => setToast(""), 3500); };

  const shot = result.shot || {};
  const fps = shot.fps || 30;
  const sceneStart = shot.best_shot_start_frame != null ? shot.best_shot_start_frame / fps : 0;
  const sceneEnd = shot.best_shot_end_frame != null ? (shot.best_shot_end_frame + 1) / fps : 0;
  const overlayVisible = !!result.video_url && time >= sceneStart && time < sceneEnd;
  const remainingRatio = sceneEnd > sceneStart ? (sceneEnd - time) / (sceneEnd - sceneStart) : 0;
  const shopUrl = productInfo.productUrl || shoppingSearchUrl(productInfo.productName);

  const download = () => {
    const a = document.createElement("a");
    a.href = result.video_url;
    a.download = "billboard-slots-placement." + (result.ext || "webm");
    document.body.appendChild(a); a.click(); a.remove();
  };

  const grabFrame = async () => {
    const v = videoRef.current;
    if (!v) return result.placed_image_url;
    try {
      const c = document.createElement("canvas");
      c.width = v.videoWidth; c.height = v.videoHeight;
      c.getContext("2d").drawImage(v, 0, 0);
      return c.toDataURL("image/jpeg", 0.85);
    } catch { return result.placed_image_url; }
  };

  const findObject = async (text) => {
    const q = (typeof text === "string" ? text : query).trim();
    setBusy(true);
    let search = q || productInfo.productName;
    let label = search;
    if (apiKey) {
      try {
        const frame = await grabFrame();
        const info = await identifyObject(frame, q ? "Find this object: " + q : "Identify the placed product: " + productInfo.productName, apiKey);
        search = info.search_query || info.product_name || search;
        label = info.product_name || search;
      } catch { /* fall back to the typed query */ }
    }
    setLinks([{ label: "Shopping results for " + label, url: shoppingSearchUrl(search) }, { label: "Web search for " + label, url: "https://www.google.com/search?q=" + encodeURIComponent(search) }]);
    setBusy(false);
  };

  const similar = async () => {
    setBusy(true);
    const base = productInfo.productDesc || productInfo.productName;
    let q = base;
    if (apiKey) {
      try {
        const info = await identifyObject(result.placed_image_url || result.background_url, "Describe products similar to this: " + base, apiKey);
        q = info.search_query || q;
      } catch { /* keep base */ }
    }
    setSimilarLinks([
      { label: "Similar products: " + q, url: shoppingSearchUrl(q) },
      { label: "Similar products: " + q + " (alternatives)", url: shoppingSearchUrl(q + " alternatives") },
      { label: "Similar products under a different brand", url: shoppingSearchUrl("best " + q) },
    ]);
    setBusy(false);
  };

  const startVoice = () => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SR) { showToast("Voice input is not supported here."); return; }
    const rec = new SR();
    rec.lang = navigator.language || "en-US";
    rec.onresult = (e) => {
      const said = e.results[0][0].transcript;
      const cleaned = said.replace(/^(please\s+)?(find|search for|show me|buy)\s+(this\s+|the\s+)?/i, "").replace(/\s+(online|to buy)[.!?]?$/i, "").trim();
      setQuery(cleaned || said);
      findObject(cleaned || said);
    };
    rec.onend = () => setListening(false);
    rec.onerror = () => setListening(false);
    setListening(true);
    rec.start();
  };

  if (result.error) {
    return (
      <div className="page"><div className="card">
        <h2>Something went wrong</h2>
        <p className="error-msg">{result.error}</p>
        <button className="btn-secondary" onClick={onReset}>Start over</button>
      </div></div>
    );
  }

  return (
    <div className="page">
      <div className="card" data-testid="result">
        <div className="result-header">
          <CheckCircle2 size={28} color="#34d399" />
          <h2>{result.demo ? "Sample result" : "Your placement is ready"}</h2>
        </div>
        <div className="video-wrap">
          <video ref={videoRef} src={result.video_url} controls playsInline preload="auto" data-testid="result-video"
            onTimeUpdate={(e) => setTime(e.currentTarget.currentTime)} onSeeked={(e) => setTime(e.currentTarget.currentTime)} />
          {overlayVisible && <SceneProductOverlay productInfo={productInfo} shopUrl={shopUrl} remainingRatio={remainingRatio} />}
        </div>
        <div className="pd-text" data-testid="shot-range">Product appears from {sceneStart.toFixed(1)}s to {sceneEnd.toFixed(1)}s</div>

        <div className="download-row">
          <button className="btn-primary" style={{ marginTop: 0 }} onClick={download} data-testid="download-btn">
            <Download size={18} /> Download video (.{result.ext || "webm"})
          </button>
        </div>

        <div className="product-card">
          {productInfo.productImage && <img className="product-thumb" src={productInfo.productImage} alt="" />}
          <div>
            <div className="product-name">{productInfo.productName}</div>
            {productInfo.productDesc && productInfo.productDesc !== productInfo.productName && <div className="product-desc">{productInfo.productDesc}</div>}
            {productInfo.productPrice && <div className="product-price">{productInfo.productPrice}</div>}
          </div>
        </div>

        <PipelineDetails result={result} />

        <div className="find-row">
          <input placeholder={"Find this object (e.g. " + productInfo.productName + ")"} value={query} onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter") findObject(); }} aria-label="Object to find" />
          <button className="action-btn" onClick={startVoice} aria-label="Voice search" style={{ width: 48, padding: 12 }}>
            {listening ? <MicOff size={16} /> : <Mic size={16} />}
          </button>
        </div>
        <div className="action-grid">
          <button className="action-btn primary" onClick={() => findObject()} disabled={busy}><Search size={16} /> Find this object</button>
          <button className="action-btn" onClick={similar} disabled={busy}><Sparkles size={16} /> Similar products</button>
          <button className="action-btn" onClick={() => window.open(shopUrl, "_blank", "noopener,noreferrer")}><ShoppingCart size={16} /> {productInfo.productUrl ? "Open product page" : "Shop this product"}</button>
        </div>

        {links.length > 0 && (
          <ul className="shop-links" data-testid="find-links">
            {links.map((l) => <li key={l.url}><a href={l.url} target="_blank" rel="noopener noreferrer">{l.label}</a></li>)}
          </ul>
        )}
        {similarLinks.length > 0 && (
          <>
            <div className="links-title">Similar products</div>
            <ul className="shop-links" data-testid="similar-links">
              {similarLinks.map((l) => <li key={l.url}><a href={l.url} target="_blank" rel="noopener noreferrer">{l.label}</a></li>)}
            </ul>
          </>
        )}

        <button className="btn-secondary" onClick={onReset}>Place another product</button>
      </div>
      {toast && <div className="toast">{toast}</div>}
    </div>
  );
}

function BeforeAfter() {
  const [pos, setPos] = useState(50);
  return (
    <div className="ba" style={{ "--pos": pos + "%" }} data-testid="before-after">
      <img src={BASE + "samples/demo-background.jpg"} alt="Original creator video frame" width="1280" height="720" loading="lazy" />
      <img className="ba-after" src={BASE + "samples/demo-placed.jpg"} alt="Same frame with the product placed by Billboard Slots" width="1280" height="720" loading="lazy" />
      <span className="ba-label left">Before</span>
      <span className="ba-label right">After</span>
      <div className="ba-handle"><div className="ba-knob"><MoveHorizontal size={20} /></div></div>
      <input type="range" min="0" max="100" value={pos} onChange={(e) => setPos(Number(e.target.value))} aria-label="Before and after comparison" />
    </div>
  );
}

const HOW = [
  ["Pick a creator background surface", "Choose where the brand sits: a studio wall, desk setup, shelf, podcast backdrop or gaming frame."],
  ["Preview your brand placement", "Use the slot preview mockup to see the brand in the scene before anything is agreed."],
  ["Launch across creators and track reach", "Place the brand in creator videos, publish, and measure views with your campaign links."],
];

const FEATURES = [
  [MonitorSmartphone, "MP4 or WebM download", "Download your video with the brand placed in the scene, ready to post or send to a sponsor."],
  [ScanSearch, "Stable-scene detection", "Scene cuts and background stability are measured frame by frame to choose where the product appears."],
  [Wand2, "Optional xAI vision", "Add your own xAI API key for vision-guided placement and image-edit blending."],
  [Clapperboard, "Scene product pop-up", "A product card appears only while the chosen scene plays, with a countdown bar and a Shop button."],
  [ShoppingBag, "Neutral shopping links", "Find this object and similar products open generic web shopping searches, or the advertiser's own product page."],
  [ShieldCheck, "Before and after review", "Compare the original frame with the placed result, and see the chosen scene and placement box."],
];

function useArcadeAssets() {
  useEffect(() => {
    if (!document.querySelector("link[data-bs-arcade]")) {
      const l = document.createElement("link");
      l.rel = "stylesheet"; l.href = BASE + "assets/billboard-arcade.css?v=vidupload1"; l.setAttribute("data-bs-arcade", "1");
      document.head.appendChild(l);
    }
    if (!document.querySelector("script[data-bs-arcade]")) {
      const a = document.createElement("script");
      a.src = BASE + "assets/monetization-config.js";
      const b = document.createElement("script");
      b.src = BASE + "assets/billboard-arcade.js?v=vidupload1"; b.setAttribute("data-bs-arcade", "1");
      a.onload = () => document.body.appendChild(b); a.onerror = () => document.body.appendChild(b);
      document.body.appendChild(a);
    }
  }, []);
}

function Landing() {
  useArcadeAssets();
  return (
    <div className="landing-page">
      <section className="section bs-arcade-home" id="billboard-wall" aria-label="Live billboard wall and spin to win">
        <div id="bs-arcade" data-mode="home" />
      </section>

      <section className="hero">
        <div className="hero-inner">
          <div>
            <div className="hero-kicker"><span className="dot" /> For creators, influencers, agencies and brands</div>
            <h1 className="hero-title ux-hero-title">Digital Creator Content <span className="grad">Billboard Slots</span></h1>
            <p className="hero-lead">Place your brand cleanly inside creator video backgrounds: no awkward ad reads, no street billboard minimums.</p>
            <div className="hero-actions">
              <a className="btn btn-grad" href={BASE + "tools/slot-preview-mockup/"}>Preview a Billboard Slot <ArrowRight size={18} /></a>
              <a className="btn btn-ghost" href={BASE + "tools/sponsorship-calculator/"}>Calculate Your Rate / ROI</a>
            </div>
            <p className="ux-role-jump">
              <a href={BASE + "for-creators/"}>For Creators</a><span aria-hidden="true"> · </span><a href={BASE + "for-agencies/"}>For Agencies</a><span aria-hidden="true"> · </span><a href={BASE + "for-brands/"}>For Brands</a>
            </p>
            <ul className="hero-facts">
              <li><strong>In the background</strong><span>Brands sit in the scene, not over it</span></li>
              <li><strong>No ad reads</strong><span>No script changes or interruptions</span></li>
              <li><strong>Preview first</strong><span>See the placement before you pitch</span></li>
            </ul>
          </div>
          <div className="hero-media">
            <div className="device">
              <div className="device-bar"><span /><span /><span /><div className="device-url">https://billboardslots.com</div></div>
              <video poster={BASE + "billboard-slots-reel-poster.jpg"} autoPlay muted loop playsInline disablePictureInPicture disableRemotePlayback preload="metadata" aria-label="Creator videos with products placed in each scene" style={{ pointerEvents: "none" }}>
                <source src={BASE + "billboard-slots-reel.mp4"} type="video/mp4" />
                <source src={BASE + "billboard-slots-reel.webm"} type="video/webm" />
              </video>
            </div>
            <p className="hero-note">Demo placements. Brands shown are not affiliated with Billboard Slots.</p>
          </div>
        </div>
      </section>

      <RoleSwitcher />

      <section className="section" id="how">
        <div className="section-head">
          <div className="eyebrow">How it works</div>
          <h2 className="section-title">How Billboard Slots works in three steps</h2>
        </div>
        <div className="steps-grid">
          {HOW.map(([t, d], i) => (
            <div className="step-card" key={t}>
              <div className="step-num">{i + 1}</div>
              <h3>{t}</h3>
              <p>{d}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="section" id="before-after" style={{ paddingTop: 0 }}>
        <div className="section-head">
          <div className="eyebrow">Before / after</div>
          <h2 className="section-title">See the brand placed in your scene</h2>
        </div>
        <div className="ba-wrap"><BeforeAfter /></div>
      </section>

      <section className="section" id="features" style={{ paddingTop: 0 }}>
        <div className="section-head">
          <div className="eyebrow">Features</div>
          <h2 className="section-title">Built for creators and the brands they work with</h2>
        </div>
        <div className="features-grid">
          {FEATURES.map(([Icon, t, d]) => (
            <div className="feature" key={t}>
              <div className="feature-icon"><Icon size={22} /></div>
              <h3>{t}</h3>
              <p>{d}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

const NAV_LINKS = [
  ["for-creators/", "Creators"],
  ["for-agencies/", "Agencies"],
  ["tools/", "Tools"],
  ["pricing/", "Pricing"],
  ["win-a-slot/", "Win a Slot"],
];

const FOOTER_COLS = [
  ["Interactive Tools", [
    ["tools/slot-preview-mockup/", "Slot Preview Mockup"],
    ["tools/sponsorship-calculator/", "Sponsorship Calculator"],
    ["tools/media-kit-generator/", "Media Kit Generator"],
    ["tools/dooh-vs-creator-calculator/", "DOOH vs. Creator Calculator"],
    ["tools/agency-campaign-planner/", "Agency Campaign Planner"],
    ["embed/", "Embeddable Widgets"],
  ]],
  ["For Creators", [
    ["for-creators/", "Creators Guide"],
    ["rates/", "Rate Benchmarks (36)"],
    ["sponsors/", "Sponsor Directory (46)"],
    ["templates/", "Free Templates (16)"],
    ["tools/pitch-email-generator/", "Pitch Email Generator"],
    ["niches/", "Niches"],
  ]],
  ["For Agencies & Brands", [
    ["for-agencies/", "Agency Hub"],
    ["for-agencies/#ag-pb-h", "Agency Playbooks"],
    ["digital-billboards/", "Digital Billboard Funnel (50 Cities)"],
    ["industries/", "Industry Buying Guides (18)"],
    ["compare/", "Ad Comparisons (19)"],
    ["for-brands/", "Brands Guide"],
  ]],
  ["Resources", [
    ["creator-billboard-slots/", "Digital Creator Content Billboard Slots"],
    ["blog/", "Blog"],
    ["glossary/", "Glossary"],
    ["whitepaper/", "Whitepaper"],
    ["pricing/", "Pricing"],
    ["book/", "Book Slots"],
    ["list-your-slot/", "List Your Slot"],
    ["win-a-slot/", "Win a Slot"],
  ]],
];

function SiteHeader() {
  return (
    <header className="header ux-header">
      <div className="header-inner">
        <a className="brand" href={BASE}>
          <img className="brand-wordmark" src={BASE + "brand/wordmark.png"} alt="Billboard Slots" width="1177" height="249" />
        </a>
        <a className="bs-top-ad" data-bs-top-ad hidden target="_blank" rel="noopener noreferrer sponsored">
          <span className="bs-top-ad-kicker">Featured product placement</span>
          <span className="bs-top-ad-name" />
          <span className="bs-top-ad-domain" />
        </a>
        <nav className="nav ux-nav" aria-label="Main">
          {NAV_LINKS.map(([h, t]) => <a key={h} href={BASE + h}>{t}</a>)}
          <a className="nav-cta ux-cta" href={BASE + "book/"}>Book Slots</a>
        </nav>
        <a className="ux-head-cta" href={BASE + "book/"}>Book Slots</a>
        <details className="ux-menu" data-testid="mobile-menu">
          <summary aria-label="Open menu"><span className="ux-menu-bars" aria-hidden="true" /><span className="ux-menu-text">Menu</span></summary>
          <nav className="ux-menu-panel" aria-label="Mobile">
            {NAV_LINKS.map(([h, t]) => <a key={h} href={BASE + h}>{t}</a>)}
            <a className="ux-menu-cta" href={BASE + "book/"}>Book Slots</a>
          </nav>
        </details>
      </div>
    </header>
  );
}

function RoleSwitcher() {
  const [role, setRole] = useState("creator");
  const tabs = useRef([]);
  const onKey = (e, i) => {
    const keys = { ArrowRight: 1, ArrowLeft: -1, Home: "home", End: "end" };
    if (!(e.key in keys)) return;
    e.preventDefault();
    const n = ROLES.length;
    const next = keys[e.key] === "home" ? 0 : keys[e.key] === "end" ? n - 1 : (i + keys[e.key] + n) % n;
    setRole(ROLES[next].id);
    tabs.current[next]?.focus();
  };
  const active = ROLES.find((r) => r.id === role) || ROLES[0];
  return (
    <section className="section ux-roles" id="paths" aria-labelledby="paths-h">
      <div className="section-head">
        <div className="eyebrow">Choose your path</div>
        <h2 className="section-title" id="paths-h">Start with the tool built for you</h2>
      </div>
      <div className="ux-tabs" role="tablist" aria-label="Choose your path">
        {ROLES.map((r, i) => (
          <button
            key={r.id}
            ref={(el) => { tabs.current[i] = el; }}
            type="button"
            role="tab"
            id={"tab-" + r.id}
            aria-selected={role === r.id}
            aria-controls={"panel-" + r.id}
            tabIndex={role === r.id ? 0 : -1}
            className={"ux-tab" + (role === r.id ? " is-active" : "")}
            onClick={() => setRole(r.id)}
            onKeyDown={(e) => onKey(e, i)}
            data-testid={"role-tab-" + r.id}
          >{r.tab}</button>
        ))}
      </div>
      <div className="ux-panel" role="tabpanel" id={"panel-" + active.id} aria-labelledby={"tab-" + active.id} data-testid={"role-panel-" + active.id}>
        <p className="ux-panel-lead">{active.lead}</p>
        <div className="ux-cards">
          {active.cards.map(([h, t, d]) => (
            <a className="ux-card" key={h + t} href={BASE + h}>
              <span className="ux-card-title">{t}</span>
              <span className="ux-card-desc">{d}</span>
              <span className="ux-card-go">Open <ArrowRight size={16} aria-hidden="true" /></span>
            </a>
          ))}
        </div>
      </div>
    </section>
  );
}

const ROLES = [
  { id: "creator", tab: "I'm a Creator", lead: "Price your background slots, present them professionally and pitch brands that sponsor creators.", cards: [
    ["tools/sponsorship-calculator/", "Sponsorship Calculator", "Estimate your fee for a sponsored segment or background billboard slot."],
    ["tools/media-kit-generator/", "Media Kit Generator", "Build a one-page media kit with your background slots, as PNG or PDF."],
    ["tools/slot-preview-mockup/", "Slot Preview Mockup", "Show a brand how its logo or product looks in your background."],
    ["sponsors/", "Sponsor Directory", "Browse 46 brands that sponsor creators, by platform and category."],
  ] },
  { id: "agency", tab: "I'm an Agency", lead: "Compare, plan and brief creator billboard campaigns for multiple clients.", cards: [
    ["tools/dooh-vs-creator-calculator/", "DOOH vs. Creator ROI Calculator", "Compare a street digital billboard budget with creator billboard slots."],
    ["tools/agency-campaign-planner/", "Agency Campaign Planner", "Split a client budget into media spend and agency fee, with a media plan export."],
    ["tools/agency-brief-generator/", "Brief & IO Generator", "Draft a campaign brief and insertion order for creator billboard slots."],
    ["for-agencies/", "Agency Hub", "Agency-type pages, playbooks, margins and approval workflows."],
  ] },
  { id: "brand", tab: "I'm a Brand", lead: "See your brand in a creator background, then plan where and how to buy.", cards: [
    ["tools/slot-preview-mockup/", "Slot Preview Mockup", "Preview your brand as a background billboard slot in a creator scene."],
    ["digital-billboards/", "Digital Billboard Guide & 50 Cities", "Street digital billboard costs by city, compared with creator slots."],
    ["industries/", "18 Industry Buying Guides", "Planning guides for creator billboard slots by industry."],
    ["compare/", "Ad-Channel Comparisons", "See how background slots compare with other ad channels."],
  ] },
];

// Visitor counter: Abacus first, then a public backup counter, then a local per-browser count.
// The displayed number never drops below the baseline or below the highest count this browser has seen.
const VISIT_BASELINE = 110;
const VISIT_TIMEOUT_MS = 3500;
const VISIT_MAX_KEY = "bs-visit-max";
const VISIT_LOCAL_KEY = "bs-visit-local";
const BACKUP_COUNTER = "https://countapi.mileshilliard.com/api/v1/";

function readStoredCount(key) {
  try { const n = Number(localStorage.getItem(key)); return Number.isFinite(n) && n > 0 ? n : 0; } catch { return 0; }
}
function writeStoredCount(key, n) {
  try { localStorage.setItem(key, String(n)); } catch { /* storage unavailable */ }
}

async function fetchCount(url, pick) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), VISIT_TIMEOUT_MS);
  try {
    const res = await fetch(url, { signal: ctrl.signal });
    if (!res.ok) throw new Error("counter unavailable");
    const value = pick(await res.json());
    if (typeof value !== "number" || !Number.isFinite(value) || value < 0) throw new Error("counter unavailable");
    return value;
  } finally {
    clearTimeout(timer);
  }
}

let visitRequest = null;
function loadVisits() {
  if (!visitRequest) {
    visitRequest = (async () => {
      const key = "bs-visit-counted";
      let counted = false;
      try { counted = sessionStorage.getItem(key) === "1"; } catch { /* storage unavailable */ }
      const action = counted ? "get" : "hit";
      let value = null;
      try {
        value = await fetchCount("https://abacus.jasoncameron.dev/" + action + "/billboardslots.com/homepage", (d) => d.value);
      } catch {
        try {
          // Backup counter starts from 1, so add the baseline to keep the series continuous.
          const backup = await fetchCount(BACKUP_COUNTER + action + "/billboardslots-com-homepage", (d) => d.value);
          value = VISIT_BASELINE + backup;
        } catch {
          let local = Math.max(readStoredCount(VISIT_LOCAL_KEY), VISIT_BASELINE, readStoredCount(VISIT_MAX_KEY));
          if (!counted) local += 1;
          writeStoredCount(VISIT_LOCAL_KEY, local);
          value = local;
        }
      }
      if (!counted) { try { sessionStorage.setItem(key, "1"); } catch { /* storage unavailable */ } }
      const shown = Math.max(value, VISIT_BASELINE, readStoredCount(VISIT_MAX_KEY));
      writeStoredCount(VISIT_MAX_KEY, shown);
      return shown;
    })();
  }
  return visitRequest;
}

function VisitCounter() {
  const [visits, setVisits] = useState(null);
  useEffect(() => {
    let alive = true;
    loadVisits().then((v) => { if (alive) setVisits(v); }).catch(() => {});
    return () => { alive = false; };
  }, []);
  return (
    <div className={"visit-counter" + (visits === null ? " is-pending" : "")} data-testid="visit-counter" aria-hidden={visits === null ? "true" : undefined}>
      {visits === null ? " " : visits.toLocaleString("en-GB") + " visits"}
    </div>
  );
}

function Footer({ showCounter }) {
  return (
    <footer className="footer ux-footer">
      <div className="footer-inner ux-footer-inner">
        <div className="ux-footer-top">
        <div className="ux-footer-brand">
          <a className="brand" href={BASE}>
            <img className="brand-wordmark footer-wordmark" src={BASE + "brand/wordmark.png"} alt="Billboard Slots" width="1177" height="249" loading="lazy" />
          </a>
          <p>Digital Creator Content Billboard Slots for creators, influencers, agencies and brands.</p>
        </div>
        <nav className="ux-footer-cols" aria-label="Footer">
          {FOOTER_COLS.map(([title, links]) => (
            <div className="ux-footer-col" key={title}>
              <h2>{title}</h2>
              <ul>
                {links.map(([h, t]) => <li key={h + t}><a href={h.startsWith("#") ? h : BASE + h}>{t}</a></li>)}
              </ul>
            </div>
          ))}
        </nav>
        </div>
        <div className="ux-footer-bottom">
          <div>AI brand placement for creators and influencers</div>
          {showCounter && <VisitCounter />}
        </div>
      </div>
    </footer>
  );
}

function GuidesLinks() {
  return (
    <section className="section home-links ux-guides" id="guides" aria-labelledby="guides-h">
      <div className="section-head">
        <div className="eyebrow">Guides</div>
        <h2 className="section-title" id="guides-h">Guides for creators, agencies and brands</h2>
      </div>
      <div className="ux-guides-grid">
          <div className="ux-guide-col">
            <h3>Creators</h3>
            <ul>
              <li><a href={BASE + "for-creators/"}>Product placement for creators and influencers</a></li>
              <li><a href={BASE + "platforms/"}>Creator ad slots and product placement by platform</a></li>
              <li><a href={BASE + "platforms/youtube/"}>YouTube product placement for creators</a></li>
              <li><a href={BASE + "platforms/tiktok/"}>TikTok product placement for creators</a></li>
              <li><a href={BASE + "platforms/instagram/"}>Instagram product placement for creators</a></li>
              <li><a href={BASE + "platforms/twitch/"}>Product placement for Twitch streamers</a></li>
              <li><a href={BASE + "verticals/"}>Product placement ideas by creator niche</a></li>
              <li><a href={BASE + "niches/"}>Background billboard slots by creator niche</a></li>
              <li><a href={BASE + "rates/"}>Creator sponsorship rates and CPM benchmarks</a></li>
              <li><a href={BASE + "sponsors/"}>Brand sponsor directory for creators</a></li>
              <li><a href={BASE + "templates/"}>Free creator and agency sponsorship templates</a></li>
            </ul>
          </div>
          <div className="ux-guide-col">
            <h3>Tools</h3>
            <ul>
              <li><a href={BASE + "tools/"}>Free creator tools</a></li>
              <li><a href={BASE + "tools/slot-preview-mockup/"}>Creator background billboard mockup generator</a></li>
              <li><a href={BASE + "tools/sponsorship-calculator/"}>Sponsorship and background placement rate calculator</a></li>
              <li><a href={BASE + "tools/creator-rate-calculator/"}>Creator rate calculator for brand deals</a></li>
              <li><a href={BASE + "tools/media-kit-generator/"}>Creator media kit and background slot card generator</a></li>
              <li><a href={BASE + "tools/pitch-email-generator/"}>Brand sponsorship pitch email generator</a></li>
              <li><a href={BASE + "embed/"}>Free embeddable widgets and sponsor badges</a></li>
            </ul>
          </div>
          <div className="ux-guide-col">
            <h3>Agencies &amp; Brands</h3>
            <ul>
              <li><a href={BASE + "for-agencies/"}>Billboard Slots for agencies</a></li>
              <li><a href={BASE + "for-brands/"}>Product placement in creator videos, for brands</a></li>
              <li><a href={BASE + "digital-billboards/"}>Digital billboard slots: costs, cities and buying guide</a></li>
              <li><a href={BASE + "industries/"}>Industry buying guides for creator billboard slots</a></li>
              <li><a href={BASE + "compare/"}>Creator sponsorship and monetization comparisons</a></li>
              <li><a href={BASE + "creator-billboard-slots/"}>Digital Creator Content Billboard Slots guide</a></li>
              <li><a href={BASE + "glossary/"}>Video advertising and product placement glossary</a></li>
            </ul>
          </div>
      </div>
      <details className="ux-blog-list">
        <summary>All 27 blog articles</summary>
        <ul>
              <li><a href={BASE + "blog/product-placement-in-creator-content-future-of-advertising/"}>Why Product Placement in Creator Content Is the Future of Advertising</a></li>
              <li><a href={BASE + "blog/ad-fatigue-and-the-limits-of-interruptive-ads/"}>Ad Fatigue and the Limits of Interruptive Advertising</a></li>
              <li><a href={BASE + "blog/creator-economy-growth-brand-budgets/"}>The Creator Economy Keeps Growing, and Brand Budgets Are Following</a></li>
              <li><a href={BASE + "blog/trust-and-authenticity-in-creator-recommendations/"}>Trust and Authenticity in Creator Recommendations</a></li>
              <li><a href={BASE + "blog/shoppable-video-and-social-commerce/"}>Shoppable Video and Social Commerce: From Watching to Buying</a></li>
              <li><a href={BASE + "blog/ai-virtual-product-placement-explained/"}>AI Virtual Product Placement Explained: Inserting Products After Production</a></li>
              <li><a href={BASE + "blog/measuring-product-placement-in-creator-content/"}>Measuring Product Placement in Creator Content</a></li>
              <li><a href={BASE + "blog/disclosure-rules-for-product-placement/"}>Disclosure Rules for Product Placement: FTC, ASA, CAP and Ofcom Guidance</a></li>
              <li><a href={BASE + "blog/how-to-product-placement-for-brands-and-creators/"}>How to Use Product Placement in Creator Content: A Guide for Brands and Creators</a></li>
              <li><a href={BASE + "blog/history-of-product-placement-film-tv/"}>A Short History of Product Placement, from Early Cinema to AI Insertion</a></li>
              <li><a href={BASE + "blog/product-placement-case-studies-film-tv/"}>Product Placement Case Studies from Film and TV, and What Creators Can Learn</a></li>
              <li><a href={BASE + "blog/creator-rates-pricing-product-placement/"}>Creator Rates and Pricing for Product Placement: What Shapes the Deal</a></li>
              <li><a href={BASE + "blog/how-to-choose-creators-for-product-placement/"}>How to Choose Creators for Product Placement</a></li>
              <li><a href={BASE + "blog/scene-selection-for-product-placement/"}>Scene Selection for Product Placement: How to Find the Right Moment in a Video</a></li>
              <li><a href={BASE + "blog/brand-safety-creator-product-placement/"}>Brand Safety in Creator Product Placement</a></li>
              <li><a href={BASE + "blog/product-placement-youtube-tiktok-instagram/"}>Product Placement on YouTube, TikTok and Instagram: What Differs by Platform</a></li>
              <li><a href={BASE + "blog/product-placement-connected-tv-streaming/"}>Product Placement on Connected TV and Streaming Services</a></li>
              <li><a href={BASE + "blog/product-placement-gaming-virtual-worlds/"}>Product Placement in Gaming and Virtual Worlds</a></li>
              <li><a href={BASE + "blog/product-placement-small-businesses/"}>Product Placement for Small Businesses: A Practical Starting Guide</a></li>
              <li><a href={BASE + "blog/roi-framework-product-placement/"}>An ROI Framework for Product Placement in Creator Content</a></li>
              <li><a href={BASE + "blog/contracts-usage-rights-creator-product-placement/"}>Contracts and Usage Rights for Creator Product Placement</a></li>
              <li><a href={BASE + "blog/ethics-of-ai-product-placement/"}>The Ethics of AI Product Placement</a></li>
              <li><a href={BASE + "blog/ftc-asa-eu-disclosure-differences/"}>FTC, ASA and EU Disclosure Rules: How Product Placement Requirements Differ</a></li>
              <li><a href={BASE + "blog/retail-media-and-product-placement/"}>Retail Media and Product Placement: Connecting Creator Content with the Point of Sale</a></li>
              <li><a href={BASE + "blog/attribution-for-product-placement/"}>Attribution for Product Placement in Creator Content</a></li>
              <li><a href={BASE + "blog/evergreen-versus-campaign-creator-content/"}>Evergreen versus Campaign Content: Where Product Placement Lasts Longest</a></li>
              <li><a href={BASE + "blog/product-placement-glossary/"}>Product Placement Glossary: Key Terms for Brands and Creators</a></li>
        </ul>
      </details>
    </section>
  );
}

export default function App() {

  const [page, setPage] = useState("upload");
  const [productInfo, setProductInfo] = useState(null);
  const [result, setResult] = useState(null);
  const [status, setStatus] = useState({ status: "analyzing", progress: 0, message: "" });
  const [apiKey, setApiKey] = useState(getStoredKey());
  const [error, setError] = useState("");

  const handleRun = async (job) => {
    setError("");
    setProductInfo(job);
    setStatus({ status: "analyzing", progress: 0, message: "" });
    setPage("processing");
    try {
      const r = await runPipeline({ ...job, apiKey, onStatus: (s, p, m) => setStatus({ status: s, progress: p, message: m }) });
      setResult(r);
    } catch (e) {
      console.error(e);
      setResult({ error: e.message || String(e) });
    }
    setPage("result");
  };

  const handleSampleDemo = async () => {
    try {
      const meta = await (await fetch(BASE + "samples/demo-result.json")).json();
      setProductInfo({ ...meta.product, productImage: BASE + "samples/sample_product.png" });
      setResult({
        ...meta,
        demo: true,
        video_url: BASE + "samples/demo-result.mp4",
        ext: "mp4",
        background_url: BASE + "samples/demo-background.jpg",
        bbox_image_url: BASE + "samples/demo-bbox.jpg",
        placed_image_url: BASE + "samples/demo-placed.jpg",
      });
      setPage("result");
    } catch (e) {
      setError("Sample result unavailable: " + e.message);
    }
  };

  useEffect(() => { window.scrollTo(0, 0); }, [page]);

  const handleReset = () => { setPage("upload"); setProductInfo(null); setResult(null); };

  return (
    <div className="app">
      <style>{`@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }`}</style>
      <SiteHeader />

      {page === "upload" && <Landing onSampleDemo={handleSampleDemo} />}
      {page === "upload" && (
        <div className="try">
          <div className="section-head" style={{ paddingTop: 56, marginBottom: 28 }}>
            <div className="eyebrow">Try it</div>
            <h2 className="section-title">Place a brand product in one of your own videos</h2>
          </div>
          <UploadPage onRun={handleRun} onSampleDemo={handleSampleDemo} apiKey={apiKey} setApiKey={setApiKey} error={error} />
        </div>
      )}
      {page === "processing" && <ProcessingPage status={status} />}
      {page === "result" && <ResultPage result={result} productInfo={productInfo} apiKey={apiKey} onReset={handleReset} />}
      {page === "upload" && <GuidesLinks />}
      <Footer showCounter={page === "upload"} />
    </div>
  );
}
