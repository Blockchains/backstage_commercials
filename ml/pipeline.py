import os
import sys
import json
import argparse
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from server.processor import run_job  # noqa: E402


def run_pipeline(video_path: str, product_path: str, product_description: str, out_dir: str = "renders") -> dict:
    """Run the same pipeline the web app uses and return the job record."""
    out = Path(out_dir).resolve()
    out.mkdir(parents=True, exist_ok=True)
    job = {
        "job_id": "cli",
        "video_path": str(Path(video_path).resolve()),
        "product_path": str(Path(product_path).resolve()),
        "product_name": product_description,
        "product_description": product_description,
        "status": "uploaded",
    }

    def cb(job_id, status, progress, message="", output_url=None):
        job.update(status=status, progress=progress, message=message)
        if output_url:
            job["output_url"] = output_url
        print(f"[{progress:3d}%] {status}: {message}")

    run_job(job, cb)
    if job["status"] != "completed":
        raise RuntimeError(f"Pipeline failed: {job.get('message')}")
    job["output_path"] = str(out / "cli_output.mp4")
    return job


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the full product placement pipeline")
    parser.add_argument("video", help="Path to input video file")
    parser.add_argument("product", help="Path to product image (transparent PNG)")
    parser.add_argument("description", help="Product description (e.g. 'Bicycle')")
    args = parser.parse_args()

    result = run_pipeline(args.video, args.product, args.description)
    print(json.dumps({k: v for k, v in result.items() if k != "video_path"}, indent=2, default=str))
