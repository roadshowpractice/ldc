"""Composite the 32 untouched source frames into the crimson wall poster."""
from pathlib import Path
from datetime import datetime
import argparse
import csv
import hashlib

from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=root / "32-chads-on-a-wall.png")
parser.add_argument("--display-font", default="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf")
parser.add_argument("--label-font", default="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")
args = parser.parse_args()

with (root / "dec-08-burst.tsv").open(newline="") as file:
    rows = list(csv.DictReader(file, delimiter="\t"))
if len(rows) != 32 or len({row["video_id"] for row in rows}) != 32:
    raise SystemExit("Expected 32 unique source videos")

with Image.open(root / "crimson-wall-plate.png") as plate:
    canvas = ImageOps.fit(plate.convert("RGB"), (1920, 1080), method=Image.Resampling.LANCZOS)
draw = ImageDraw.Draw(canvas)
title = ImageFont.truetype(args.display_font, 112)
label = ImageFont.truetype(args.label_font, 28)
index_font = ImageFont.truetype(args.label_font, 16)
ink = "#fff0dc"

draw.text((960, 129), "32 CHADS ON A WALL", font=title, anchor="mm",
          fill=ink, stroke_width=3, stroke_fill="#180709")
draw.text((960, 227), "32 YOUTUBE SHORTS IN 40 MINUTES  /  DEC 8, 2026 UTC", font=label,
          anchor="mm", fill="#ffc3ae", stroke_width=2, stroke_fill="#160708")

seen = set()
for position, row in enumerate(rows):
    number = int(row["number"])
    if number != position + 1:
        raise SystemExit("Manifest must be numbered in chronological order")
    timestamp = datetime.fromisoformat(row["release_utc"])
    video = row["video_id"]
    path = root / "frames" / f"{number:02d}-{video}.jpg"
    seen.add(hashlib.sha256(path.read_bytes()).hexdigest())

    slot, column = divmod(position, 16)
    left = 66 + column * 112
    top = 405 + slot * 294
    width, height = 100, 178
    draw.rounded_rectangle((left - 5, top - 5, left + width + 5, top + height + 31),
                           radius=6, fill="#16090a", outline="#bc5343", width=2)
    with Image.open(path) as raw:
        # This YouTube preview pillarboxes a 9:16 picture inside 120×90.
        # Trim the outer bars only and leave the actual frame content intact.
        frame = raw.convert("RGB").crop((35, 0, 85, 90))
        canvas.paste(ImageOps.fit(frame, (width, height), method=Image.Resampling.LANCZOS),
                     (left, top))
    draw.text((left + width / 2, top + height + 16),
              f"{number:02d} · {timestamp:%M:%S}", font=index_font,
              anchor="mm", fill=ink)

if len(seen) != 32:
    raise SystemExit("Expected 32 distinct frame files")
canvas.save(args.output, optimize=True)
