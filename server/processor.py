import os
import sys
import shutil
import subprocess
import cv2
import numpy as np
from PIL import Image
from pathlib import Path
from threading import Thread

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ml.select_frame import find_best_product_placement_shot
from ml.insert_product import recursive_placement
from ml import xai_insert

RENDER_DIR = Path(__file__).resolve().parent.parent / "renders"
RENDER_DIR.mkdir(parents=True, exist_ok=True)

try:
    import ultralytics  # noqa: F401  (optional; enables YOLO person-occlusion compositing)
    _yolo_available = True
except Exception:
    _yolo_available = False


def _clip_bbox(bbox_pixels: dict, w: int, h: int):
    x1 = max(0, min(int(bbox_pixels["x1"]), w - 1))
    y1 = max(0, min(int(bbox_pixels["y1"]), h - 1))
    x2 = max(0, min(int(bbox_pixels["x2"]), w))
    y2 = max(0, min(int(bbox_pixels["y2"]), h))
    return x1, y1, x2, y2


def _open_writer(path: str, fps: float, size):
    for fcc in ("avc1", "mp4v"):
        writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*fcc), fps, size)
        if writer.isOpened():
            return writer
    raise RuntimeError(f"Could not open a video writer for {path}")


def _finalize(tmp_path: Path, output_path: Path, source_video: str) -> str:
    """Re-encode to browser-playable H.264 (yuv420p, faststart) and copy audio from the source if present."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        shutil.move(str(tmp_path), str(output_path))
        return str(output_path)
    has_audio = False
    if shutil.which("ffprobe"):
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
             "-of", "csv=p=0", source_video], capture_output=True, text=True)
        has_audio = bool(probe.stdout.strip())
    cmd = [ffmpeg, "-y", "-loglevel", "error", "-i", str(tmp_path)]
    if has_audio:
        cmd += ["-i", source_video, "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(output_path)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not output_path.exists():
        print(f"ffmpeg re-encode failed: {res.stderr[-500:]}")
        shutil.move(str(tmp_path), str(output_path))
    else:
        tmp_path.unlink(missing_ok=True)
    return str(output_path)


def _fit_product(product_img_path: str, pw: int, ph: int) -> Image.Image:
    """Scale the product to fit inside the box, keeping its aspect ratio, bottom-centred."""
    prod = Image.open(product_img_path).convert("RGBA")
    bbox = prod.getbbox() if prod.getextrema()[3][0] < 255 else None
    if bbox:
        prod = prod.crop(bbox)
    scale = min(pw / prod.width, ph / prod.height)
    nw, nh = max(1, int(prod.width * scale)), max(1, int(prod.height * scale))
    prod = prod.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    canvas.paste(prod, ((pw - nw) // 2, ph - nh), prod)
    return canvas


def _fit_bbox_to_product(bbox: dict, product_img_path: str, w: int, h: int) -> dict:
    """Reshape the placement box to the product's aspect ratio, keeping its bottom edge and centre."""
    prod = Image.open(product_img_path).convert("RGBA")
    bb = prod.getbbox() if prod.getextrema()[3][0] < 255 else None
    if bb:
        prod = prod.crop(bb)
    aspect = prod.width / max(1, prod.height)
    x1, y1, x2, y2 = _clip_bbox(bbox, w, h)
    bw, bh = x2 - x1, y2 - y1
    if bw <= 0 or bh <= 0:
        return bbox
    # Use the box's larger extent so a box of the wrong shape does not shrink the product.
    nh = max(bh, bw / aspect)
    nw = nh * aspect
    if nh > h * 0.6:
        nh = h * 0.6
        nw = nh * aspect
    cx = (x1 + x2) / 2
    nx1 = int(round(max(0, min(w - nw, cx - nw / 2))))
    ny1 = int(round(max(0, min(h - nh, y2 - nh))))
    return {"x1": nx1, "y1": ny1, "x2": int(round(nx1 + nw)), "y2": int(round(ny1 + nh))}


def _composite(
    video_path: str,
    begin_frame: int,
    end_frame: int,
    product_img_path: str,
    placed_image_path: str | None,
    bbox_pixels: dict,
    output_path: str,
) -> str:
    """Write the full video: frames inside [begin_frame, end_frame] get the product.

    If placed_image_path is a blended frame (xAI edit), its box region (plus margin) is
    copied; otherwise the product image is pasted with its alpha channel.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {video_path}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    x1, y1, x2, y2 = _clip_bbox(bbox_pixels, w, h)
    output_path = Path(output_path)
    if x2 <= x1 or y2 <= y1:
        raise RuntimeError(f"Invalid placement box {bbox_pixels} for video {w}x{h}")

    if placed_image_path:
        placed = cv2.imread(placed_image_path, cv2.IMREAD_COLOR)
        if placed is None:
            raise RuntimeError(f"Cannot read placed image {placed_image_path}")
        if placed.shape[1] != w or placed.shape[0] != h:
            placed = cv2.resize(placed, (w, h), interpolation=cv2.INTER_AREA)
        m = max(4, int(0.08 * max(x2 - x1, y2 - y1)))
        rx1, ry1, rx2, ry2 = max(0, x1 - m), max(0, y1 - m), min(w, x2 + m), min(h, y2 + m)
        patch = placed[ry1:ry2, rx1:rx2]
    else:
        rx1, ry1 = x1, y1
        overlay = _fit_product(product_img_path, x2 - x1, y2 - y1)

    tmp_path = output_path.with_name(output_path.stem + "_tmp.mp4")
    writer = _open_writer(str(tmp_path), fps, (w, h))
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if begin_frame <= idx <= end_frame:
            if placed_image_path:
                frame[ry1:ry2, rx1:rx2] = patch
            else:
                fp = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
                fp.paste(overlay, (x1, y1), overlay)
                frame = cv2.cvtColor(np.array(fp.convert("RGB")), cv2.COLOR_RGB2BGR)
        writer.write(frame)
        idx += 1
    cap.release()
    writer.release()
    return _finalize(tmp_path, output_path, video_path)


def _composite_with_yolo(video_path, begin_frame, end_frame, placed_image_path, bbox_pixels, output_path) -> str:
    from ml.generate_video import generate_video
    tmp = str(Path(output_path).with_name(Path(output_path).stem + "_yolo.mp4"))
    generate_video(
        filename=placed_image_path,
        video_path=video_path,
        begin_frame=begin_frame,
        end_frame=end_frame,
        product_bbox=(bbox_pixels["x1"], bbox_pixels["y1"], bbox_pixels["x2"], bbox_pixels["y2"]),
        output_path=tmp,
        person_expand_px=4,
        feather_px=3,
        edge_smooth_px=3,
        recover_original_under_person=0.85,
        recover_blur_ksize=3,
    )
    # YOLO writes only the shot; splice it back into the full clip.
    return _splice_shot(video_path, tmp, begin_frame, end_frame, output_path)


def _splice_shot(video_path, shot_path, begin_frame, end_frame, output_path) -> str:
    cap = cv2.VideoCapture(video_path)
    shot = cv2.VideoCapture(shot_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    out = Path(output_path)
    tmp = out.with_name(out.stem + "_tmp.mp4")
    writer = _open_writer(str(tmp), fps, (w, h))
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if begin_frame <= idx <= end_frame:
            ok2, sf = shot.read()
            if ok2:
                frame = sf if sf.shape[:2] == (h, w) else cv2.resize(sf, (w, h))
        writer.write(frame)
        idx += 1
    cap.release()
    shot.release()
    writer.release()
    Path(shot_path).unlink(missing_ok=True)
    return _finalize(tmp, out, video_path)


def _get_frame_range(video_path: str) -> tuple:
    cap = cv2.VideoCapture(video_path)
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    cap.release()
    max_frames = int(fps * 10)
    return 0, min(total - 1, max_frames) if total > 0 else 149


def run_job(job: dict, status_callback):
    job_id = job["job_id"]
    video_path = job["video_path"]
    product_path = job["product_path"]
    product_desc = job.get("product_description") or job.get("product_name", "Product")

    try:
        status_callback(job_id, "analyzing", 5, "Analyzing scene structure")
        shot = find_best_product_placement_shot(video_path=video_path)
        begin_frame = shot.get("best_shot_start_frame")
        end_frame = shot.get("best_shot_end_frame")
        job["shot"] = {k: shot.get(k) for k in ("best_shot_start_frame", "best_shot_end_frame", "score", "explanations")}
        cap = cv2.VideoCapture(video_path)
        job["shot"]["fps"] = cap.get(cv2.CAP_PROP_FPS) or 30
        cap.release()

        if begin_frame is None:
            status_callback(job_id, "extracting", 10, "No clear shot boundaries found; using the first 10 seconds")
            begin_frame, end_frame = _get_frame_range(video_path)
            job["shot"]["best_shot_start_frame"] = begin_frame
            job["shot"]["best_shot_end_frame"] = end_frame
        begin_frame, end_frame = int(begin_frame), int(end_frame)

        status_callback(job_id, "extracting", 15, "Extracting placement frame")
        cap = cv2.VideoCapture(video_path)
        mid_frame = (begin_frame + end_frame) // 2
        cap.set(cv2.CAP_PROP_POS_FRAMES, mid_frame)
        ok, frame = cap.read()
        cap.release()
        if not ok:
            raise RuntimeError(f"Failed to read frame {mid_frame}")
        background_path = str(RENDER_DIR / f"{job_id}_background.png")
        cv2.imwrite(background_path, frame)
        h, w = frame.shape[:2]

        status_callback(job_id, "placing", 30, "Positioning product in scene")
        placement_trace = []
        placed_image, bbox_coords = recursive_placement(
            background_path, product_path, product_desc, max_iters=4, work_dir=str(RENDER_DIR),
            trace=placement_trace,
        )
        job["placement_trace"] = placement_trace
        job["shot"]["llm_analysis"] = shot.get("llm_analysis")
        if bbox_coords is None:
            pw, ph = int(w * 0.2), int(h * 0.2)
            cx, cy = int(w * 0.5), int(h * 0.6)
            bbox_coords = {"x1": cx - pw // 2, "y1": cy - ph // 2, "x2": cx + pw // 2, "y2": cy + ph // 2}
            job["placement_source"] = "default"
        else:
            job["placement_source"] = "llm"
        bbox_coords = dict(zip(("x1", "y1", "x2", "y2"), _clip_bbox(bbox_coords, w, h)))
        bbox_coords = _fit_bbox_to_product(bbox_coords, product_path, w, h)
        job["bbox"] = bbox_coords

        preview = frame.copy()
        bx = bbox_coords
        cv2.rectangle(preview, (bx["x1"], bx["y1"]), (bx["x2"], bx["y2"]), (255, 0, 255), 3)
        cv2.imwrite(str(RENDER_DIR / f"{job_id}_bbox.png"), preview)

        # Build the pasted reference frame (always available as fallback).
        pasted_path = str(RENDER_DIR / f"{job_id}_pasted.png")
        bg = Image.open(background_path).convert("RGBA")
        x1, y1, x2, y2 = bbox_coords["x1"], bbox_coords["y1"], bbox_coords["x2"], bbox_coords["y2"]
        if x2 <= x1 or y2 <= y1:
            raise RuntimeError(f"Placement box is empty: {bbox_coords}")
        ov = _fit_product(product_path, x2 - x1, y2 - y1)
        bg.paste(ov, (x1, y1), ov)
        bg.convert("RGB").save(pasted_path)

        blended_path = None
        if xai_insert.available():
            status_callback(job_id, "placing", 45, "Blending product into the scene with xAI image editing")
            try:
                blended_path = str(RENDER_DIR / f"{job_id}_placed.png")
                xai_insert.blend_product(background_path, product_path, bbox_coords, product_desc, blended_path)
                job["blend_backend"] = "xai"
            except Exception as e:
                print(f"xAI blend failed ({e}); using alpha paste")
                blended_path = None
        if blended_path is None:
            job["blend_backend"] = "paste"
            blended_path = pasted_path

        status_callback(job_id, "rendering", 60, "Rendering output video")
        output_filename = f"{job_id}_output.mp4"
        output_path = RENDER_DIR / output_filename
        if _yolo_available and os.getenv("USE_YOLO", "true").lower() == "true":
            try:
                _composite_with_yolo(video_path, begin_frame, end_frame, blended_path, bbox_coords, str(output_path))
            except Exception as e:
                print(f"YOLO composite failed ({e}), using direct composite")
                _composite(video_path, begin_frame, end_frame, product_path, blended_path, bbox_coords, str(output_path))
        else:
            _composite(video_path, begin_frame, end_frame, product_path, blended_path, bbox_coords, str(output_path))

        # Save a preview frame from the middle of the placed shot for product discovery.
        cap = cv2.VideoCapture(str(output_path))
        cap.set(cv2.CAP_PROP_POS_FRAMES, mid_frame)
        ok, out_frame = cap.read()
        cap.release()
        if ok:
            cv2.imwrite(str(RENDER_DIR / f"{job_id}_frame.jpg"), out_frame)

        status_callback(job_id, "completed", 100, "", f"/renders/{output_filename}")

    except Exception as e:
        import traceback
        traceback.print_exc()
        status_callback(job_id, "failed", 0, str(e))


def start_processor(job: dict, jobs_store: dict):
    def update(job_id, status, progress, message="", output_url=None):
        if job_id in jobs_store:
            jobs_store[job_id].update({
                "status": status,
                "progress": progress,
                "message": message,
            })
            if output_url:
                jobs_store[job_id]["output_url"] = output_url

    def run():
        try:
            run_job(job, update)
        except Exception as e:
            import traceback
            traceback.print_exc()
            update(job["job_id"], "failed", 0, str(e))

    Thread(target=run, daemon=True).start()
