"""Download the numbered YouTube frame preview for each verified Short."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

from PIL import Image

root = Path(__file__).resolve().parent
frames = root / "frames"
frames.mkdir(exist_ok=True)
with (root / "dec-08-burst.tsv").open(newline="") as source:
    rows = list(csv.DictReader(source, delimiter="\t"))

def fetch(row):
    name = f"{int(row['number']):02d}-{row['video_id']}.jpg"
    with urlopen(row["frame_url"], timeout=25) as response:
        raw = response.read()
    with Image.open(BytesIO(raw)) as frame:
        if frame.format != "JPEG" or frame.size != (120, 90):
            raise ValueError(f"Unexpected frame for {name}")
        frame.load()
    (frames / name).write_bytes(raw)
    return (hashlib.sha256(raw).hexdigest(), name)

with ThreadPoolExecutor(max_workers=12) as pool:
    records = list(pool.map(fetch, rows))
if len({digest for digest, _ in records}) != 32:
    raise ValueError("Expected 32 distinct frame files")
(frames / "SHA256SUMS").write_text(
    "".join(f"{digest}  {name}\n" for digest, name in records)
)
