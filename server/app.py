import os
import uuid
import base64
import json
from pathlib import Path
from datetime import datetime, timezone
from dotenv import load_dotenv
from flask import Flask, request, jsonify, send_from_directory, abort
from werkzeug.exceptions import HTTPException
from flask_cors import CORS
from werkzeug.utils import secure_filename

from server.agents.find_product import ask_search_product_agent
from server.agents.add_to_cart import ask_add_to_shopping_cart
from server.agents.search_similar import ask_search_similar_agent
from server.processor import start_processor

load_dotenv()

app = Flask(__name__)

origins = os.getenv("CORS_ORIGINS", "*")
CORS(app, origins=origins.split(","))

BASE = Path(__file__).resolve().parent.parent

TMP_DIR = BASE / os.getenv("TMP_IMAGES_DIR", "tmp_images")
TMP_DIR.mkdir(parents=True, exist_ok=True)

UPLOAD_DIR = BASE / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

RENDER_DIR = BASE / "renders"
RENDER_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_VIDEO = {"mp4", "mov", "avi", "webm", "mkv"}
ALLOWED_IMAGE = {"png", "jpg", "jpeg", "webp"}


def _ext( filename: str) -> str:
    return filename.rsplit(".", 1)[-1].lower() if "." in filename else ""


def _image_to_data_url(path: Path) -> str:
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    data = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{data}"


def resolve_frame(data: dict):
    """Find the frame to analyse: a render job's output frame, or an uploaded image name."""
    job_id = str(data.get("job_id") or "")
    if job_id and job_id.isalnum():
        for name in (f"{job_id}_frame.jpg", f"{job_id}_placed.png", f"{job_id}_pasted.png"):
            if (RENDER_DIR / name).exists():
                return _image_to_data_url(RENDER_DIR / name)
    ref = str(data.get("image_url") or "")
    if ref.startswith("data:image/"):
        return ref
    if ref.startswith("/renders/"):
        ref = ref[len("/renders/"):]
    name = secure_filename(Path(ref).name)
    if name:
        for folder in (TMP_DIR, RENDER_DIR, UPLOAD_DIR):
            if (folder / name).is_file():
                return _image_to_data_url(folder / name)
    return None


# ---------------------------------------------------------------------------
# Render jobs — in-memory store (swap for DB/Redis in production)
# ---------------------------------------------------------------------------
RENDER_JOBS: dict[str, dict] = {}


@app.errorhandler(Exception)
def handle_error(error):
    if isinstance(error, HTTPException):
        return jsonify({"error": error.description}), error.code
    app.logger.exception(error)
    return jsonify({"error": str(error)}), 500


@app.get("/health")
def health():
    from ml._llm import PROVIDER, MODEL
    return jsonify({"status": "ok", "llm_provider": PROVIDER, "llm_model": MODEL})


@app.post("/render")
def create_render():
    if "video" not in request.files:
        return jsonify({"error": "video file is required"}), 400
    if "product_image" not in request.files:
        return jsonify({"error": "product_image file is required"}), 400

    video = request.files["video"]
    product_img = request.files["product_image"]
    product_name = request.form.get("product_name", "Product")
    product_desc = request.form.get("product_description", "")
    product_price = request.form.get("product_price", "")

    ve = _ext(video.filename)
    pe = _ext(product_img.filename)
    if ve not in ALLOWED_VIDEO:
        return jsonify({"error": f"Unsupported video format: .{ve}"}), 400
    if pe not in ALLOWED_IMAGE:
        return jsonify({"error": f"Unsupported image format: .{pe}"}), 400

    job_id = uuid.uuid4().hex[:12]

    video_name = secure_filename(f"{job_id}_video.{ve}")
    product_name_f = secure_filename(f"{job_id}_product.{pe}")
    video.save(str(UPLOAD_DIR / video_name))
    product_img.save(str(UPLOAD_DIR / product_name_f))

    RENDER_JOBS[job_id] = {
        "job_id": job_id,
        "status": "uploaded",
        "video_path": str(UPLOAD_DIR / video_name),
        "product_path": str(UPLOAD_DIR / product_name_f),
        "product_name": product_name,
        "product_description": product_desc,
        "product_price": product_price,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "output_url": None,
    }

    start_processor(RENDER_JOBS[job_id], RENDER_JOBS)

    return jsonify({"job_id": job_id, "status": "uploaded"})


@app.get("/render/status/<job_id>")
def render_status(job_id: str):
    job = RENDER_JOBS.get(job_id)
    if not job:
        return jsonify({"error": "Job not found"}), 404
    return jsonify({
        "job_id": job["job_id"],
        "status": job["status"],
        "progress": job.get("progress", 0),
        "message": job.get("message", ""),
        "created_at": job["created_at"],
    })


@app.get("/render/result/<job_id>")
def render_result(job_id: str):
    job = RENDER_JOBS.get(job_id)
    if not job:
        return jsonify({"error": "Job not found"}), 404
    if job["status"] != "completed":
        return jsonify({"error": "Job not yet completed", "status": job["status"]}), 400

    return jsonify({
        "job_id": job["job_id"],
        "status": "completed",
        "video_url": job.get("output_url"),
        "product_name": job.get("product_name"),
        "frame_url": f"/renders/{job['job_id']}_frame.jpg" if (RENDER_DIR / f"{job['job_id']}_frame.jpg").exists() else None,
        "shot": job.get("shot"),
        "bbox": job.get("bbox"),
        "placement_source": job.get("placement_source"),
        "blend_backend": job.get("blend_backend"),
        "placement_trace": job.get("placement_trace", []),
        "bbox_image_url": f"/renders/{job['job_id']}_bbox.png" if (RENDER_DIR / f"{job['job_id']}_bbox.png").exists() else None,
        "placed_image_url": next((f"/renders/{n}" for n in (f"{job['job_id']}_placed.png", f"{job['job_id']}_pasted.png") if (RENDER_DIR / n).exists()), None),
        "background_url": f"/renders/{job['job_id']}_background.png",
        "product_image_url": "/uploads/" + Path(job["product_path"]).name,
        "product_description": job.get("product_description"),
        "product_price": job.get("product_price"),
    })


@app.get("/uploads/<path:filename>")
def serve_upload(filename: str):
    return send_from_directory(UPLOAD_DIR, filename)


@app.get("/renders/<path:filename>")
def serve_render(filename: str):
    return send_from_directory(RENDER_DIR, filename)


# ---------------------------------------------------------------------------
# Existing agent endpoints
# ---------------------------------------------------------------------------

@app.post("/find-it-on-amazon")
def find_it_on_amazon():
    data = request.get_json(force=True, silent=True) or {}
    frame = resolve_frame(data)
    hint = str(data.get("product_name") or "").strip()
    if not frame and not hint:
        return jsonify({"error": "Provide job_id, image_url or product_name"}), 400
    text_prompt = data.get("user_prompt") or (f"Find {hint} on Amazon" if hint else "Find the placed product on Amazon")
    return jsonify(ask_search_product_agent(input_image=frame, text_prompt=text_prompt, product_hint=hint))


@app.post("/select-similar-from-amazon")
def select_similar_from_amazon():
    data = request.get_json(force=True)
    product_description = data.get("product_description")
    if not product_description:
        return jsonify({"error": "product_description is required"}), 400
    k = max(1, min(int(data.get("k") or 2), 5))
    links = ask_search_similar_agent(product_description, k=k)
    return jsonify({"amazon_links": links})


@app.post("/select-similar-from-amazon/add_to_list")
def select_similar_from_amazon_and_add_to_list():
    data = request.get_json(force=True)
    product_description = data.get("product_description")
    if not product_description:
        return jsonify({"error": "product_description is required"}), 400
    links = ask_search_similar_agent(product_description, k=1)
    return jsonify({"amazon_links": links})


@app.route("/add-it-to-shopping-cart", methods=["POST"])
def add_it_to_shopping_cart():
    data = request.get_json(force=True)
    product_url = data.get("product_url")
    if not product_url:
        return jsonify({"error": "product_url is required"}), 400
    return jsonify(ask_add_to_shopping_cart(product_url))


@app.route("/add-it-to-shopping-list", methods=["POST"])
def add_it_to_shopping_list():
    data = request.get_json(force=True)
    product_url = data.get("product_url")
    if not product_url:
        return jsonify({"error": "product_url is required"}), 400
    return jsonify(ask_add_to_shopping_cart(product_url, add_to_wishlist="wishlist"))


# ---------------------------------------------------------------------------
# Serve the built React client (client/dist) from the same origin, if present
# ---------------------------------------------------------------------------
CLIENT_DIST = BASE / "client" / "dist"


@app.get("/", defaults={"path": ""})
@app.get("/<path:path>")
def serve_client(path: str):
    if not CLIENT_DIST.is_dir():
        abort(404)
    target = CLIENT_DIST / path
    if path and target.is_file():
        return send_from_directory(CLIENT_DIST, path)
    return send_from_directory(CLIENT_DIST, "index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8000")))
