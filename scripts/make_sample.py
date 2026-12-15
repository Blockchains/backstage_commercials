"""Create the demo assets: a short royalty-free sample clip (generated with ffmpeg,
three shots of a room with a table) and a transparent product PNG (a water bottle).

Usage: python -m scripts.make_sample [out_dir]
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def make_bottle(path: Path, w=300, h=700):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # cap
    d.rounded_rectangle([105, 10, 195, 80], radius=12, fill=(30, 60, 120, 255))
    # neck
    d.rectangle([118, 75, 182, 150], fill=(150, 200, 235, 235))
    # shoulders + body
    d.polygon([(118, 150), (40, 230), (40, 660), (260, 660), (260, 230), (182, 150)], fill=(120, 185, 225, 235))
    d.rounded_rectangle([40, 600, 260, 680], radius=30, fill=(100, 165, 210, 240))
    # highlight
    d.rounded_rectangle([62, 250, 88, 620], radius=12, fill=(210, 240, 255, 170))
    # label
    d.rectangle([40, 330, 260, 500], fill=(245, 245, 240, 255))
    d.rectangle([40, 330, 260, 350], fill=(20, 110, 90, 255))
    d.rectangle([40, 480, 260, 500], fill=(20, 110, 90, 255))
    d.text((92, 395), "AQUA", fill=(20, 80, 70, 255), font_size=52)
    d.text((104, 450), "SPRING", fill=(20, 80, 70, 255), font_size=24)
    img.save(path)


def make_clip(path: Path):
    # Shot 1: warm room, wooden table at the bottom. Shot 2: cooler room, shelf.
    # Shot 3: darker room. Each 4 s at 25 fps, 960x540, with slight camera drift.
    shots = [
        ("0xE8D8C0", "0x8B5A2B", 380, "0xC0A080"),
        ("0xC8D8E8", "0x5A3A22", 330, "0x90A0B0"),
        ("0xD8D0C8", "0x704020", 400, "0xA09080"),
    ]
    inputs, filters = [], []
    for i, (wall, table, ty, accent) in enumerate(shots):
        inputs += ["-f", "lavfi", "-i", f"color=c={wall}:s=960x540:r=25:d=4"]
        filters.append(
            f"[{i}:v]drawbox=x=0:y={ty}:w=960:h={540 - ty}:color={table}:t=fill,"
            f"drawbox=x=0:y={ty}:w=960:h=8:color=0x3E2610:t=fill,"
            f"drawbox=x=60:y=60:w=220:h=160:color={accent}:t=fill,"
            f"drawbox=x=70:y=70:w=200:h=140:color=0xF4F0E8:t=fill,"
            f"drawbox=x=700:y=90:w=160:h=200:color={accent}:t=fill,"
            f"noise=alls=4:allf=t,format=yuv420p[v{i}]"
        )
    fc = ";".join(filters) + ";" + "".join(f"[v{i}]" for i in range(len(shots))) + f"concat=n={len(shots)}:v=1:a=0[v]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc, "-map", "[v]",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(path)], check=True)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "demo-output")
    out.mkdir(parents=True, exist_ok=True)
    make_bottle(out / "product_bottle.png")
    make_clip(out / "sample_clip.mp4")
    print(out / "product_bottle.png", out / "sample_clip.mp4")
