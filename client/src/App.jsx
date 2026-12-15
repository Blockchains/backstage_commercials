import { useState, useRef, useCallback, useEffect } from "react";
import {
  Film, Package, X, ShoppingCart, Search, CheckCircle2, Loader2, Sparkles, Mic, MicOff, Download,
} from "lucide-react";
import {
  BASE, runPipeline, getStoredKey, storeKey, shoppingSearchUrl, safeHttpUrl, identifyObject,
} from "./pipeline";


const baseStyles = `
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: Inter, system-ui, Arial, sans-serif; background: #0a0e17; color: #f0f4ff; }
  button { cursor: pointer; font: inherit; }
  input, textarea { font: inherit; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: rgba(255,255,255,0.04); }
  ::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.12); border-radius: 99px; }

  .app { min-height: 100vh; display: flex; flex-direction: column; }

  .header {
    height: 72px; display: flex; align-items: center; justify-content: center;
    border-bottom: 1px solid rgba(255,255,255,0.06); flex-shrink: 0;
  }
  .header-inner {
    width: 100%; max-width: 1200px; padding: 0 28px;
    display: flex; align-items: center; justify-content: space-between;
  }
  .brand { display: flex; align-items: center; gap: 12px; font-size: 22px; font-weight: 700; letter-spacing: -0.3px; }
  .brand-icon {
    width: 36px; height: 36px; border-radius: 10px;
    background: linear-gradient(135deg, #6366f1, #a855f7);
    display: flex; align-items: center; justify-content: center; font-size: 18px;
  }
  .brand span { background: linear-gradient(90deg, #e0e7ff, #a5b4fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }

  .page { flex: 1; display: flex; align-items: center; justify-content: center; padding: 32px 28px; }
  .card {
    width: 100%; max-width: 860px; background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08); border-radius: 24px;
    padding: 48px; backdrop-filter: blur(12px);
  }
  .card-title { font-size: 26px; font-weight: 700; margin-bottom: 6px; }
  .card-subtitle { color: rgba(255,255,255,0.5); font-size: 15px; margin-bottom: 32px; }

  .drop-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 24px; }
  .drop-zone {
    border: 2px dashed rgba(255,255,255,0.12); border-radius: 16px;
    padding: 40px 20px; text-align: center; transition: all 0.2s;
    position: relative; min-height: 200px;
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px;
  }
  .drop-zone.dragging { border-color: #6366f1; background: rgba(99,102,241,0.06); }
  .drop-zone.has-file { border-color: rgba(255,255,255,0.08); padding: 16px; }
  .drop-icon { width: 40px; height: 40px; color: rgba(255,255,255,0.25); }
  .drop-label { font-size: 14px; color: rgba(255,255,255,0.45); }
  .drop-hint { font-size: 12px; color: rgba(255,255,255,0.25); }
  .drop-preview {
    width: 100%; height: 100%; object-fit: contain; border-radius: 12px;
    max-height: 180px;
  }
  .drop-remove {
    position: absolute; top: 8px; right: 8px; width: 28px; height: 28px;
    border-radius: 50%; border: none; background: rgba(0,0,0,0.6);
    color: white; display: flex; align-items: center; justify-content: center;
  }
  .drop-filename { font-size: 13px; color: rgba(255,255,255,0.6); margin-top: 6px; }

  .form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
  .form-group { display: flex; flex-direction: column; gap: 6px; }
  .form-group label { font-size: 13px; font-weight: 500; color: rgba(255,255,255,0.55); text-transform: uppercase; letter-spacing: 0.5px; }
  .form-group input, .form-group textarea {
    background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px; padding: 12px 14px; color: white; outline: none; transition: border-color 0.2s;
  }
  .form-group input:focus, .form-group textarea:focus { border-color: #6366f1; }
  .form-group textarea { resize: vertical; min-height: 80px; }

  .btn-primary {
    width: 100%; margin-top: 20px; padding: 16px;
    border: none; border-radius: 14px;
    background: linear-gradient(135deg, #6366f1, #a855f7);
    color: white; font-size: 16px; font-weight: 600;
    display: flex; align-items: center; justify-content: center; gap: 10px;
    transition: opacity 0.2s;
  }
  .btn-primary:hover { opacity: 0.9; }
  .btn-primary:disabled { opacity: 0.4; cursor: not-allowed; }

  .processing { text-align: center; padding: 40px 0; }
  .processing-icon { margin-bottom: 24px; }
  .processing h2 { font-size: 22px; font-weight: 600; margin-bottom: 8px; }
  .processing p { color: rgba(255,255,255,0.5); margin-bottom: 32px; }

  .progress-track {
    width: 100%; height: 6px; border-radius: 99px;
    background: rgba(255,255,255,0.06); overflow: hidden; margin-bottom: 24px;
  }
  .progress-fill {
    height: 100%; border-radius: 99px;
    background: linear-gradient(90deg, #6366f1, #a855f7);
    transition: width 0.5s ease;
  }
  .step-list { text-align: left; max-width: 400px; margin: 0 auto; }
  .step {
    display: flex; align-items: center; gap: 12px; padding: 10px 0;
    font-size: 14px; color: rgba(255,255,255,0.4);
  }
  .step.active { color: rgba(255,255,255,0.9); }
  .step.done { color: #34d399; }
  .step-icon { width: 20px; height: 20px; flex-shrink: 0; }

  .result-header { display: flex; align-items: center; gap: 16px; margin-bottom: 24px; }
  .result-header h2 { font-size: 22px; font-weight: 600; }

  .video-wrap {
    width: 100%; border-radius: 16px; overflow: hidden;
    background: black; margin-bottom: 20px; position: relative;
  }
  .video-wrap video { width: 100%; display: block; max-height: 520px; }

  .product-card {
    display: grid; grid-template-columns: 100px 1fr; gap: 16px;
    padding: 16px; border-radius: 16px;
    background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.06);
    margin-bottom: 20px;
  }
  .product-thumb {
    width: 100px; height: 100px; border-radius: 12px; object-fit: cover;
    background: rgba(255,255,255,0.04);
  }
  .product-name { font-size: 18px; font-weight: 600; margin-bottom: 4px; }
  .product-desc { font-size: 13px; color: rgba(255,255,255,0.5); margin-bottom: 8px; }
  .product-price { font-size: 20px; font-weight: 700; color: #a5b4fc; }

  .action-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; margin-bottom: 20px; }
  .action-btn {
    padding: 14px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.08);
    background: rgba(255,255,255,0.03); color: white; font-size: 14px; font-weight: 500;
    display: flex; align-items: center; justify-content: center; gap: 8px;
    transition: all 0.2s;
  }
  .action-btn:hover { background: rgba(255,255,255,0.06); border-color: rgba(255,255,255,0.14); }
  .action-btn.primary { background: linear-gradient(135deg, #6366f1, #a855f7); border: none; }
  .action-btn.primary:hover { opacity: 0.9; }
  .action-btn:disabled { opacity: 0.4; cursor: not-allowed; }

  .brand-logo { width: 36px; height: 36px; border-radius: 10px; display: block; }
  .brand-dot { -webkit-text-fill-color: #a855f7; }
  .brand-tagline { font-size: 13px; color: rgba(255,255,255,0.45); text-align: right; }
  .landing { flex-direction: column; gap: 24px; }
  .promo { width: 100%; max-width: 860px; border-radius: 18px; overflow: hidden; background: #000; border: 1px solid rgba(255,255,255,0.08); aspect-ratio: 16 / 9; }
  .promo-video { width: 100%; height: 100%; object-fit: cover; display: block; }
  .pipeline-details { margin-bottom: 20px; padding: 14px 16px; border-radius: 14px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.06); }
  .pipeline-details summary { cursor: pointer; font-weight: 600; font-size: 15px; }
  .pd-section { margin-top: 12px; }
  .pd-text { font-size: 13px; color: rgba(255,255,255,0.75); margin-bottom: 4px; }
  .pd-list { margin: 4px 0 0 18px; font-size: 13px; color: rgba(255,255,255,0.65); }
  .pd-ok { color: #34d399; }
  .pd-bad { color: #f87171; }
  .pd-frames { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 8px; }
  .pd-frames figure { margin: 0; min-width: 0; }
  .pd-frames img { width: 100%; border-radius: 8px; display: block; }
  .pd-frames figcaption { font-size: 11px; color: rgba(255,255,255,0.5); margin-top: 4px; text-align: center; }

  .shop-links { list-style: none; margin-bottom: 20px; display: flex; flex-direction: column; gap: 6px; }
  .shop-links a { color: #a5b4fc; font-size: 13px; word-break: break-all; }

  .btn-secondary {
    width: 100%; padding: 14px; border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.08); background: transparent;
    color: rgba(255,255,255,0.6); font-size: 14px; font-weight: 500;
    transition: all 0.2s;
  }
  .btn-secondary:hover { background: rgba(255,255,255,0.04); color: white; }

  .toast {
    position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%);
    padding: 14px 24px; border-radius: 14px;
    background: rgba(16, 24, 40, 0.96); border: 1px solid rgba(255,255,255,0.08);
    backdrop-filter: blur(12px); font-size: 14px;
    display: flex; align-items: center; gap: 10px;
    z-index: 100; box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    animation: toast-in 0.3s ease;
  }
  @keyframes toast-in { from { opacity: 0; transform: translateX(-50%) translateY(12px); } to { opacity: 1; transform: translateX(-50%) translateY(0); } }

  .error-msg { color: #f87171; font-size: 13px; margin-top: 4px; }

  .form-row > *, .drop-grid > *, .form-group, .form-group input, .form-group textarea { min-width: 0; max-width: 100%; }
  .form-group input, .form-group textarea { width: 100%; }
  .header-inner > * { min-width: 0; }
  html, body { overflow-x: hidden; max-width: 100%; }

  .scene-overlay {
    position: absolute; left: 12px; bottom: 56px; max-width: min(340px, calc(100% - 24px));
    display: grid; grid-template-columns: 64px 1fr; gap: 12px; align-items: center;
    padding: 10px 12px; border-radius: 12px; cursor: pointer;
    background: rgba(10, 14, 23, 0.88); border: 1px solid rgba(255,255,255,0.12);
    backdrop-filter: blur(10px); color: #f0f4ff; text-align: left;
    animation: overlay-in 0.25s ease;
  }
  @keyframes overlay-in { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }
  .scene-overlay img { width: 64px; height: 64px; object-fit: contain; border-radius: 8px; background: rgba(255,255,255,0.06); }
  .scene-overlay-title { font-size: 14px; font-weight: 600; }
  .scene-overlay-desc { font-size: 12px; color: rgba(255,255,255,0.6); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .scene-overlay-price { font-size: 13px; font-weight: 700; color: #a5b4fc; }
  .scene-overlay-cta { font-size: 11px; color: #34d399; margin-top: 2px; }
  .scene-countdown { grid-column: 1 / -1; height: 3px; border-radius: 99px; background: rgba(255,255,255,0.1); overflow: hidden; }
  .scene-countdown > div { height: 100%; background: linear-gradient(90deg, #6366f1, #a855f7); }

  .find-row { display: flex; gap: 8px; margin-bottom: 16px; }
  .find-row input {
    flex: 1; min-width: 0; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px; padding: 10px 12px; color: white; outline: none;
  }
  .find-row input:focus { border-color: #6366f1; }
  .icon-btn {
    width: 44px; flex-shrink: 0; border-radius: 10px; border: 1px solid rgba(255,255,255,0.08);
    background: rgba(255,255,255,0.03); color: white; display: flex; align-items: center; justify-content: center;
  }
  .icon-btn.listening { background: #ef4444; border-color: #ef4444; }
  .links-title { font-size: 12px; text-transform: uppercase; letter-spacing: 0.5px; color: rgba(255,255,255,0.45); margin-bottom: 6px; }

  @media (max-width: 640px) {
    .drop-grid, .form-row, .action-grid { grid-template-columns: 1fr; }
    .card { padding: 28px 20px; }
    .header-inner { padding: 0 16px; }
    .header-inner > div:last-child { display: none; }
    .brand { font-size: 19px; }
    .brand-tagline { font-size: 11px; max-width: 120px; }
    .pd-frames { grid-template-columns: 1fr; }
    .page { padding: 20px 12px; }
    .scene-overlay { left: 8px; bottom: 48px; grid-template-columns: 48px 1fr; }
    .scene-overlay img { width: 48px; height: 48px; }
  }
`;
const extraStyles = `
  .key-panel { margin-top: 20px; padding: 14px 16px; border-radius: 14px; background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.06); }
  .key-panel summary { cursor: pointer; font-weight: 600; font-size: 14px; }
  .key-row { display: flex; gap: 8px; margin-top: 10px; flex-wrap: wrap; }
  .key-row input { flex: 1; min-width: 160px; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 10px 12px; color: white; }
  .key-row button { padding: 10px 14px; border-radius: 10px; border: 1px solid rgba(255,255,255,0.12); background: rgba(255,255,255,0.05); color: white; }
  .key-note { font-size: 12px; color: rgba(255,255,255,0.5); margin-top: 8px; }
  .mode-badge { display: inline-block; font-size: 12px; padding: 4px 10px; border-radius: 99px; background: rgba(99,102,241,0.15); color: #c7d2fe; margin-top: 10px; }
  .sample-row { display: flex; gap: 10px; margin-top: 14px; flex-wrap: wrap; }
  .sample-row button { flex: 1; min-width: 140px; padding: 12px; border-radius: 12px; border: 1px solid rgba(255,255,255,0.1); background: rgba(255,255,255,0.03); color: #e0e7ff; font-size: 14px; }
  .scene-overlay-cta.shop { background: linear-gradient(135deg, #6366f1, #a855f7); }
  .download-row { display: flex; gap: 12px; margin-bottom: 20px; flex-wrap: wrap; }
  .download-row a, .download-row button { flex: 1; min-width: 150px; text-align: center; text-decoration: none; }
  .find-row { display: flex; gap: 8px; margin-bottom: 14px; align-items: center; }
  .find-row input { flex: 1; min-width: 0; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.08); border-radius: 10px; padding: 12px 14px; color: white; }
  .links-title { font-size: 14px; font-weight: 600; margin-bottom: 8px; }
  @media (max-width: 640px) {
    .page { padding: 16px 12px; }
    .card { padding: 22px 16px; border-radius: 18px; }
    .drop-grid, .form-row { grid-template-columns: 1fr; }
    .action-grid { grid-template-columns: 1fr; }
    .product-card { grid-template-columns: 72px 1fr; }
    .product-thumb { width: 72px; height: 72px; }
    .header-inner { padding: 0 14px; }
    .brand-tagline { font-size: 11px; }
  }
`;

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
        Stored only in this browser (localStorage) and sent only to api.x.ai for placement, critic review and blending.
        Without a key, FBA.ai uses built-in placement and compositing that always works.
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
  const hidePromo = new URLSearchParams(window.location.search).has("nopromo");
  const canRender = videoFile && productImg && productName.trim();

  const useSample = async () => {
    setVideoFile(await fetchAsFile("samples/sample_clip.mp4", "sample_clip.mp4"));
    setProductImg(await fetchAsFile("samples/sample_product.png", "sample_product.png"));
    setProductName("Water Bottle");
    setProductDesc("clear blue reusable water bottle");
  };

  const handleRender = () => {
    const url = productUrl.trim() ? safeHttpUrl(productUrl.trim()) : "";
    if (productUrl.trim() && !url) { setLocalError("Product page URL must start with http:// or https://"); return; }
    onRun({ videoFile, productFile: productImg, productName: productName.trim(), productDesc: productDesc.trim() || productName.trim(), productPrice, productUrl: url, productImage: URL.createObjectURL(productImg) });
  };

  return (
    <div className="page landing">
      {!hidePromo && (
        <div className="promo">
          <video className="promo-video" src={BASE + "fba-promo.mp4"} poster={BASE + "fba-promo-poster.png"} autoPlay muted loop playsInline controls preload="metadata" />
        </div>
      )}
      <div className="card">
        <h1 className="card-title">Place your product into a scene</h1>
        <p className="card-subtitle">Upload a video and a product image. Everything runs in your browser.</p>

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
          Render Product into Video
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
            <Loader2 size={48} style={{ color: "#6366f1", animation: "spin 1.5s linear infinite" }} />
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
    a.download = "fba-ai-placement." + (result.ext || "webm");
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
    if (!SR) { showToast("Voice input is not supported in this browser."); return; }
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
        background_url: BASE + "samples/demo-background.png",
        bbox_image_url: BASE + "samples/demo-bbox.png",
        placed_image_url: BASE + "samples/demo-placed.png",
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
      <style>{baseStyles}</style>
      <style>{extraStyles}</style>
      <style>{`@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }`}</style>
      <header className="header">
        <div className="header-inner">
          <div className="brand">
            <img className="brand-logo" src={BASE + "logo.svg"} alt="" width="36" height="36" />
            <span>FBA<span className="brand-dot">.ai</span></span>
          </div>
          <div className="brand-tagline">Film Background Adplacements with AI</div>
        </div>
      </header>
      {page === "upload" && <UploadPage onRun={handleRun} onSampleDemo={handleSampleDemo} apiKey={apiKey} setApiKey={setApiKey} error={error} />}
      {page === "processing" && <ProcessingPage status={status} />}
      {page === "result" && <ResultPage result={result} productInfo={productInfo} apiKey={apiKey} onReset={handleReset} />}
    </div>
  );
}
