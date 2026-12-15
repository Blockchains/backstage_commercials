import { useState, useRef, useCallback, useEffect, useMemo } from "react";
import {
  Upload,
  Film,
  Package,
  X,
  Play,
  ShoppingCart,
  Heart,
  Search,
  CheckCircle2,
  Loader2,
  Sparkles,
  Mic,
  MicOff,
} from "lucide-react";

const API = import.meta.env.VITE_API_BASE || "";

const styles = `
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

  .amazon-links { list-style: none; margin-bottom: 20px; display: flex; flex-direction: column; gap: 6px; }
  .amazon-links a { color: #a5b4fc; font-size: 13px; word-break: break-all; }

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

function DropZone({ icon: DropIcon, label, hint, accept, file, onFile, mimePrefix }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);

  const handleDrop = useCallback((e) => {
    e.preventDefault(); setDragging(false);
    const f = e.dataTransfer.files[0];
    if (f && f.type.startsWith(mimePrefix)) onFile(f);
  }, [onFile, mimePrefix]);

  const handleChange = (e) => {
    const f = e.target.files[0];
    if (f) onFile(f);
  };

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
            <video src={URL.createObjectURL(file)} className="drop-preview" />
          )}
          <div className="drop-filename">{file.name}</div>
          <button className="drop-remove" onClick={(e) => { e.stopPropagation(); onFile(null); }}>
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
      <input ref={inputRef} type="file" accept={accept} onChange={handleChange} style={{ display: "none" }} />
    </div>
  );
}

function UploadPage({ onStartRender }) {
  const [video, setVideo] = useState(null);
  const [productImg, setProductImg] = useState(null);
  const [productName, setProductName] = useState("");
  const [productDesc, setProductDesc] = useState("");
  const [productPrice, setProductPrice] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const canRender = video && productImg && productName.trim();

  const handleRender = async () => {
    if (!canRender) return;
    setLoading(true); setError("");

    const form = new FormData();
    form.append("video", video);
    form.append("product_image", productImg);
    form.append("product_name", productName);
    form.append("product_description", productDesc || productName);
    if (productPrice) form.append("product_price", productPrice);

    try {
      const res = await fetch(`${API}/render`, { method: "POST", body: form });
      if (!res.ok) {
        const err = await res.json().catch(() => ({}));
        throw new Error(err.error || `Server error: ${res.status}`);
      }
      const data = await res.json();
      onStartRender(data.job_id, {
        productName, productDesc: productDesc || productName, productPrice,
        productImage: URL.createObjectURL(productImg),
      });
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page landing">
      {!new URLSearchParams(window.location.search).has("nopromo") && <div className="promo">
        <video
          className="promo-video"
          src="/fba-promo.mp4"
          poster="/fba-promo-poster.png"
          autoPlay
          muted
          loop
          playsInline
          preload="metadata"
          aria-label="FBA.ai demo: placing a product into a film scene"
        />
      </div>}
      <div className="card">
        <div className="card-title">Add a product to your video</div>
        <div className="card-subtitle">Upload a video and a product image. We'll place it naturally into the scene.</div>

        <div className="drop-grid">
          <DropZone
            icon={Film} label="Upload your video"
            hint="MP4, MOV — any length" accept="video/*" mimePrefix="video/"
            file={video} onFile={setVideo}
          />
          <DropZone
            icon={Package} label="Upload product image"
            hint="PNG with transparency works best" accept="image/*" mimePrefix="image/"
            file={productImg} onFile={setProductImg}
          />
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Product name</label>
            <input
              placeholder="e.g. Wooden Coffee Table"
              value={productName}
              onChange={(e) => setProductName(e.target.value)}
            />
          </div>
          <div className="form-group">
            <label>Price (optional)</label>
            <input
              placeholder="e.g. $249.99"
              value={productPrice}
              onChange={(e) => setProductPrice(e.target.value)}
            />
          </div>
        </div>

        <div className="form-group">
          <label>Description (optional)</label>
          <textarea
            placeholder="Describe the product for AI placement..."
            value={productDesc}
            onChange={(e) => setProductDesc(e.target.value)}
          />
        </div>

        {error && <div className="error-msg">{error}</div>}

        <button className="btn-primary" disabled={!canRender || loading} onClick={handleRender}>
          {loading ? <Loader2 size={18} className="spin" /> : <Sparkles size={18} />}
          {loading ? "Uploading..." : "Render Product into Video"}
        </button>
      </div>
    </div>
  );
}

const STATUS_STEPS = {
  "analyzing": 0,
  "extracting": 1,
  "placing": 2,
  "rendering": 3,
};
const STATUS_LABELS = {
  "analyzing": "Analyzing scene structure",
  "extracting": "Detecting placement surfaces",
  "placing": "Positioning product in scene",
  "rendering": "Blending with AI generation",
  "completed": "Finalizing output video",
};
const STATUS_ORDER = ["uploaded", "analyzing", "extracting", "placing", "rendering", "completed", "failed"];

function ProcessingPage({ jobId, onDone, onError }) {
  const [statusData, setStatusData] = useState({ status: "uploaded", progress: 0, message: "" });
  const steps = useMemo(() => Object.values(STATUS_LABELS), []);

  useEffect(() => {
    let cancelled = false;
    let retries = 0;

    const poll = async () => {
      while (!cancelled) {
        try {
          const res = await fetch(`${API}/render/status/${jobId}`);
          if (!res.ok) throw new Error(`Status fetch failed: ${res.status}`);
          const data = await res.json();
          if (cancelled) return;
          setStatusData(data);

          if (data.status === "completed") {
            onDone(jobId);
            return;
          }
          if (data.status === "failed") {
            onError(data.message || "Processing failed");
            return;
          }
          retries = 0;
        } catch (e) {
          retries++;
          if (retries > 30) {
            onError("Status check failed: " + e.message);
            return;
          }
        }
        await new Promise((r) => setTimeout(r, 2000));
      }
    };
    poll();
    return () => { cancelled = true; };
  }, [jobId, onDone, onError]);

  const activeIdx = STATUS_STEPS[statusData.status] ?? (
    statusData.status === "completed" ? steps.length : -1
  );
  const doneCount = activeIdx;
  const progress = statusData.progress / 100;

  return (
    <div className="page">
      <div className="card" style={{ maxWidth: 520 }}>
        <div className="processing">
          <div className="processing-icon">
            <Loader2 size={48} className="spin" style={{ color: "#6366f1", animation: "spin 1.5s linear infinite" }} />
          </div>
          <h2>Processing your video</h2>
          <p>{statusData.message || "Our AI is placing your product into the scene. This may take a minute."}</p>

          <div className="progress-track">
            <div className="progress-fill" style={{ width: `${Math.max(progress * 100, (doneCount / steps.length) * 100)}%` }} />
          </div>

          <div className="step-list">
            {steps.map((s, i) => (
              <div key={s} className={`step ${i < doneCount ? "done" : i === doneCount ? "active" : ""}`}>
                {i < doneCount ? <CheckCircle2 className="step-icon" /> :
                 i === doneCount ? <Loader2 size={16} className="step-icon spin" style={{ animation: "spin 1s linear infinite" }} /> :
                 <div className="step-icon" />}
                {s}
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function SceneProductOverlay({ productInfo, amazonUrl, remainingRatio }) {
  const open = () => window.open(amazonUrl, "_blank", "noopener,noreferrer");
  return (
    <div
      className="scene-overlay"
      role="button"
      tabIndex={0}
      onClick={open}
      onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); } }}
    >
      <img src={productInfo.productImage} alt={productInfo.productName} />
      <div style={{ minWidth: 0 }}>
        <div className="scene-overlay-title">{productInfo.productName}</div>
        {productInfo.productDesc && productInfo.productDesc !== productInfo.productName && (
          <div className="scene-overlay-desc">{productInfo.productDesc}</div>
        )}
        {productInfo.productPrice && <div className="scene-overlay-price">{productInfo.productPrice}</div>}
        <div className="scene-overlay-cta">View on Amazon</div>
      </div>
      <div className="scene-countdown">
        <div style={{ width: `${Math.max(0, Math.min(1, remainingRatio)) * 100}%` }} />
      </div>
    </div>
  );
}

function ResultPage({ jobId, result, productInfo, onReset }) {
  const videoRef = useRef(null);
  const [toast, setToast] = useState(null);
  const [actionLoading, setActionLoading] = useState(null);
  const [links, setLinks] = useState([]);
  const [similarLinks, setSimilarLinks] = useState([]);
  const [query, setQuery] = useState("");
  const [listening, setListening] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const recognitionRef = useRef(null);
  const speechSupported = typeof window !== "undefined" && Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);

  const fps = result?.shot?.fps || 30;
  const sceneStart = (result?.shot?.best_shot_start_frame ?? 0) / fps;
  const sceneEnd = result?.shot?.best_shot_end_frame != null ? (result.shot.best_shot_end_frame + 1) / fps : null;
  const overlayVisible = sceneEnd != null && currentTime >= sceneStart && currentTime <= sceneEnd;
  const remainingRatio = sceneEnd != null && sceneEnd > sceneStart ? (sceneEnd - currentTime) / (sceneEnd - sceneStart) : 0;
  const amazonUrl = links.find((l) => l.includes("/dp/")) || similarLinks.find((l) => l.includes("/dp/")) ||
    links[0] || "https://www.amazon.com/s?k=" + encodeURIComponent(productInfo.productName);

  const showToast = (msg) => { setToast(msg); setTimeout(() => setToast(null), 5000); };

  const post = async (endpoint, body) => {
    const res = await fetch(API + endpoint, {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || "Server error: " + res.status);
    return data;
  };

  const collectLinks = (data) => {
    const found = Array.isArray(data.amazon_link) ? data.amazon_link : data.amazon_link ? [data.amazon_link] : [];
    return [...new Set([...found, data.search_url].filter(Boolean))];
  };

  const findOnAmazon = async (promptText) => {
    const text = (typeof promptText === "string" && promptText.trim()) || query.trim();
    setActionLoading("find");
    try {
      const data = await post("/find-it-on-amazon", {
        job_id: jobId,
        product_name: productInfo.productName,
        user_prompt: text ? "Find this on Amazon: " + text : "Find " + productInfo.productName + " on Amazon",
      });
      const all = collectLinks(data);
      setLinks(all);
      showToast(all.length ? "Found " + all.length + " Amazon link" + (all.length > 1 ? "s" : "") : "No Amazon links returned");
    } catch (e) {
      showToast("Error: " + e.message);
    } finally {
      setActionLoading(null);
    }
  };

  const findSimilar = async () => {
    setActionLoading("similar");
    try {
      const desc = query.trim() || [productInfo.productName, productInfo.productDesc !== productInfo.productName ? productInfo.productDesc : ""].filter(Boolean).join(" ");
      const data = await post("/select-similar-from-amazon", { product_description: desc, k: 3 });
      const list = Array.isArray(data.amazon_links) ? data.amazon_links : data.amazon_links ? [data.amazon_links] : [];
      setSimilarLinks(list);
      showToast(list.length ? "Found " + list.length + " similar result" + (list.length > 1 ? "s" : "") : "No similar products returned");
    } catch (e) {
      showToast("Error: " + e.message);
    } finally {
      setActionLoading(null);
    }
  };

  const addSimilarToWishlist = async () => {
    setActionLoading("similar-list");
    try {
      let list = similarLinks;
      if (!list.length) {
        const desc = query.trim() || productInfo.productName;
        const data = await post("/select-similar-from-amazon", { product_description: desc, k: 3 });
        list = Array.isArray(data.amazon_links) ? data.amazon_links : [];
        setSimilarLinks(list);
      }
      showToast("Open each similar product and use Add to List on Amazon to save it to your wishlist.");
    } catch (e) {
      showToast("Error: " + e.message);
    } finally {
      setActionLoading(null);
    }
  };

  const toggleVoice = () => {
    if (!speechSupported) { showToast("Voice input is not supported in this browser."); return; }
    if (listening && recognitionRef.current) { recognitionRef.current.stop(); return; }
    const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const rec = new Recognition();
    rec.lang = navigator.language || "en-US";
    rec.interimResults = false;
    rec.maxAlternatives = 1;
    rec.onresult = (e) => {
      const said = e.results[0][0].transcript.trim();
      setQuery(said);
      const cleaned = said.replace(/^(please\s+)?(find|search for|show me|buy)\s+(this\s+|the\s+)?/i, "").replace(/\s+on amazon[.!?]?$/i, "").trim();
      findOnAmazon(cleaned || said);
    };
    rec.onerror = (e) => { showToast("Voice input failed: " + (e.error || "unknown error")); setListening(false); };
    rec.onend = () => setListening(false);
    recognitionRef.current = rec;
    setListening(true);
    rec.start();
  };

  const openAmazon = async (endpoint, key) => {
    setActionLoading(key);
    const tab = window.open("", "_blank");
    try {
      const data = await post(endpoint, {
        product_url: links.find((l) => l.includes("/dp/")) ||
          "https://www.amazon.com/s?k=" + encodeURIComponent(productInfo.productName),
      });
      if (data.open_url) {
        if (tab) tab.location = data.open_url; else window.open(data.open_url, "_blank");
        showToast("Opened Amazon in a new tab. Add the item there.");
      } else if (tab) {
        tab.close();
      }
    } catch (e) {
      if (tab) tab.close();
      showToast("Error: " + e.message);
    } finally {
      setActionLoading(null);
    }
  };

  return (
    <div className="page">
      <div className="card">
        <div className="result-header">
          <CheckCircle2 size={24} style={{ color: "#34d399" }} />
          <h2>Your video is ready</h2>
        </div>

        <div className="video-wrap">
          {result?.error ? (
            <div style={{ padding: "80px 20px", textAlign: "center", color: "#f87171" }}>
              {result.error}
            </div>
          ) : result?.video_url ? (
            <video
              ref={videoRef}
              src={API + result.video_url}
              controls
              autoPlay
              playsInline
              onTimeUpdate={(e) => setCurrentTime(e.currentTarget.currentTime || 0)}
              onSeeked={(e) => setCurrentTime(e.currentTarget.currentTime || 0)}
            />
          ) : (
            <div style={{ padding: "80px 20px", textAlign: "center", color: "rgba(255,255,255,0.3)" }}>
              Rendered video will appear here
            </div>
          )}
          {overlayVisible && result?.video_url && (
            <SceneProductOverlay productInfo={productInfo} amazonUrl={amazonUrl} remainingRatio={remainingRatio} />
          )}
        </div>

        <div className="product-card">
          <img src={productInfo.productImage} alt={productInfo.productName} className="product-thumb" />
          <div>
            <div className="product-name">{productInfo.productName}</div>
            <div className="product-desc">{productInfo.productDesc}</div>
            {productInfo.productPrice && <div className="product-price">{productInfo.productPrice}</div>}
          </div>
        </div>

        <div className="find-row">
          <input
            placeholder={"Find this ... on Amazon (e.g. " + productInfo.productName + ")"}
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter") findOnAmazon(); }}
            aria-label="Object to find on Amazon"
          />
          <button
            type="button"
            className={`icon-btn ${listening ? "listening" : ""}`}
            onClick={toggleVoice}
            title={speechSupported ? "Voice command" : "Voice input not supported in this browser"}
            aria-label="Voice command"
          >
            {listening ? <MicOff size={18} /> : <Mic size={18} />}
          </button>
        </div>

        <div className="action-grid">
          <button
            className="action-btn"
            disabled={actionLoading === "find"}
            onClick={findOnAmazon}
          >
            {actionLoading === "find" ? <Loader2 size={16} className="spin" /> : <Search size={16} />}
            Find on Amazon
          </button>
          <button
            className="action-btn primary"
            disabled={actionLoading === "cart"}
            onClick={() => openAmazon("/add-it-to-shopping-cart", "cart")}
          >
            {actionLoading === "cart" ? <Loader2 size={16} className="spin" /> : <ShoppingCart size={16} />}
            Add to Cart
          </button>
          <button
            className="action-btn"
            disabled={actionLoading === "wishlist"}
            onClick={() => openAmazon("/add-it-to-shopping-list", "wishlist")}
          >
            {actionLoading === "wishlist" ? <Loader2 size={16} className="spin" /> : <Heart size={16} />}
            Add to Wishlist
          </button>
        </div>

        <div className="action-grid" style={{ gridTemplateColumns: "1fr 1fr" }}>
          <button className="action-btn" disabled={actionLoading === "similar"} onClick={findSimilar}>
            {actionLoading === "similar" ? <Loader2 size={16} className="spin" /> : <Search size={16} />}
            Similar products
          </button>
          <button className="action-btn" disabled={actionLoading === "similar-list"} onClick={addSimilarToWishlist}>
            {actionLoading === "similar-list" ? <Loader2 size={16} className="spin" /> : <Heart size={16} />}
            Similar to wishlist
          </button>
        </div>

        {links.length > 0 && (
          <ul className="amazon-links">
            {links.map((l) => (
              <li key={l}>
                <a href={l} target="_blank" rel="noopener noreferrer">{l}</a>
              </li>
            ))}
          </ul>
        )}

        {similarLinks.length > 0 && (
          <>
            <div className="links-title">Similar products on Amazon</div>
            <ul className="amazon-links">
              {similarLinks.map((l) => (
                <li key={l}>
                  <a href={l} target="_blank" rel="noopener noreferrer">{l}</a>
                </li>
              ))}
            </ul>
          </>
        )}

        {result?.shot && (
          <details className="pipeline-details" open>
            <summary>How this placement was made</summary>
            <div className="pd-section">
              <div className="links-title">1. Scene selection</div>
              <div className="pd-text">
                Chosen shot: frames {result.shot.best_shot_start_frame}&ndash;{result.shot.best_shot_end_frame}
                {" "}({(result.shot.best_shot_start_frame / (result.shot.fps || 30)).toFixed(1)}s&ndash;{((result.shot.best_shot_end_frame + 1) / (result.shot.fps || 30)).toFixed(1)}s),
                score {Number(result.shot.score || 0).toFixed(2)}
              </div>
              <ul className="pd-list">
                {(result.shot.explanations || []).slice(2).map((e, i) => <li key={i}>{e}</li>)}
              </ul>
            </div>
            <div className="pd-section">
              <div className="links-title">2. Placement and critic checks</div>
              <ol className="pd-list">
                {(result.placement_trace || []).map((t) => (
                  <li key={t.iteration}>
                    Attempt {t.iteration + 1}: box x {Number(t.bbox.x).toFixed(2)}, y {Number(t.bbox.y).toFixed(2)},
                    w {Number(t.bbox.width).toFixed(2)}, h {Number(t.bbox.height).toFixed(2)} &mdash;
                    <span className={t.approved ? "pd-ok" : "pd-bad"}>{t.approved ? " critic approved" : " critic rejected"}</span>
                    {t.reason ? ": " + t.reason : ""}{!t.approved && t.issues ? " (" + t.issues + ")" : ""}
                  </li>
                ))}
              </ol>
              {result.bbox && (
                <div className="pd-text">
                  Final box in pixels: ({result.bbox.x1}, {result.bbox.y1}) to ({result.bbox.x2}, {result.bbox.y2}), source: {result.placement_source === "llm" ? "AI placement" : "default"}
                </div>
              )}
            </div>
            <div className="pd-section">
              <div className="links-title">3. AI blending and render</div>
              <div className="pd-text">
                Blending: {result.blend_backend === "xai" ? "xAI image editing (grok-imagine-image)" : "alpha compositing of the product image"}
              </div>
              <div className="pd-frames">
                {result.background_url && <figure><img src={API + result.background_url} alt="Selected scene frame" /><figcaption>Selected frame</figcaption></figure>}
                {result.bbox_image_url && <figure><img src={API + result.bbox_image_url} alt="Placement box" /><figcaption>Placement box</figcaption></figure>}
                {result.placed_image_url && <figure><img src={API + result.placed_image_url} alt="Blended frame" /><figcaption>Blended frame</figcaption></figure>}
              </div>
            </div>
          </details>
        )}

        <button className="btn-secondary" onClick={onReset}>
          <Upload size={16} /> Render Another
        </button>
      </div>

      {toast && <div className="toast"><CheckCircle2 size={18} style={{ color: "#34d399" }} />{toast}</div>}
    </div>
  );
}

export default function App() {
  const [page, setPage] = useState("upload");
  const [jobId, setJobId] = useState(null);
  const [productInfo, setProductInfo] = useState(null);
  const [result, setResult] = useState(null);

  const handleStartRender = (id, info) => {
    setJobId(id);
    setProductInfo(info);
    setPage("processing");
  };

  const handleProcessingDone = async (id) => {
    try {
      const res = await fetch(`${API}/render/result/${id}`);
      const data = await res.json();
      setResult(data);
    } catch {
      setResult({ job_id: id, video_url: null });
    }
    setPage("result");
  };

  const handleProcessingError = (msg) => {
    setResult({ error: msg });
    setPage("result");
  };

  useEffect(() => { window.scrollTo(0, 0); }, [page]);

  const handleReset = () => {
    setPage("upload");
    setJobId(null);
    setProductInfo(null);
    setResult(null);
  };

  return (
    <div className="app">
      <style>{styles}</style>
      <style>{`@keyframes spin { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }`}</style>

      <header className="header">
        <div className="header-inner">
          <div className="brand">
            <img className="brand-logo" src="/logo.svg" alt="" width="36" height="36" />
            <span>FBA<span className="brand-dot">.ai</span></span>
          </div>
          <div className="brand-tagline">Film Background Adplacements with AI</div>
        </div>
      </header>

      {page === "upload" && <UploadPage onStartRender={handleStartRender} />}
      {page === "processing" && (
        <ProcessingPage jobId={jobId} onDone={handleProcessingDone} onError={handleProcessingError} />
      )}
      {page === "result" && <ResultPage jobId={jobId} result={result} productInfo={productInfo} onReset={handleReset} />}
    </div>
  );
}
