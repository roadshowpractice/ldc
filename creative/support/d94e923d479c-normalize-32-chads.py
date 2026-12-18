"""Normalize existing SRTs and build an offline review page for the 32 Shorts."""
import argparse
from collections import defaultdict
import csv
from hashlib import sha256
from html import escape
from pathlib import Path, PurePosixPath
import re
import tarfile
import unicodedata

ROOT = Path(__file__).resolve().parent
STAMP = re.compile(r"(\d{1,3}):(\d{2}):(\d{2})[,.](\d{3})")
TIMING = re.compile(rf"({STAMP.pattern})[ \t]*-->[ \t]*({STAMP.pattern})(.*)")
LINE = re.compile(r"\n{2,}")

def timestamp(value):
    h, m, s, ms = map(int, STAMP.fullmatch(value).groups())
    if m >= 60 or s >= 60:
        raise ValueError(f"Invalid cue time {value}")
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}", ((h * 60 + m) * 60 + s) * 1000 + ms

def normalize(raw):
    text = unicodedata.normalize("NFC", raw.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n"))
    text = "\n".join(line.strip() for line in text.split("\n")).strip()
    if not text:
        raise ValueError("Empty subtitle file")
    cues = []
    for block in LINE.split(text):
        lines = block.splitlines()
        if lines[0].isdecimal():
            lines.pop(0)
        timing = TIMING.fullmatch(lines[0]) if lines else None
        if timing is None or len(lines) < 2:
            raise ValueError(f"Invalid SRT cue {len(cues) + 1}")
        start, start_ms = timestamp(timing.group(1))
        end, end_ms = timestamp(timing.group(6))
        if end_ms < start_ms:
            raise ValueError(f"Reversed timing in cue {len(cues) + 1}")
        settings = timing.group(11).strip()
        timing_text = f"{start} --> {end}" + (f" {settings}" if settings else "")
        cues.append((timing_text, "\n".join(lines[1:])))
    srt = "\n\n".join(f"{i}\n{timing}\n{text}" for i, (timing, text) in enumerate(cues, 1)) + "\n"
    return srt, cues

def matching_id(name, ids):
    return next((video_id for video_id in ids if video_id in name), None)

def collect(root, ids):
    available = defaultdict(list)
    if root.is_dir():
        for path in sorted(root.rglob("*")):
            if path.is_file() and path.suffix.lower() == ".srt":
                key = matching_id("/".join(path.relative_to(root).parts), ids)
                if key:
                    available[key].append((str(path.relative_to(root)), path.read_bytes()))
    else:
        with tarfile.open(root, mode="r:*") as archive:
            for item in archive:
                key = matching_id(item.name, ids)
                if key and item.isfile() and PurePosixPath(item.name).suffix.lower() == ".srt":
                    with archive.extractfile(item) as stream:
                        available[key].append((item.name, stream.read()))
    return available

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("source", type=Path, help="Directory or tar archive of the existing SRT files")
parser.add_argument("--out", type=Path, default=Path("32-chads-transcript-review"))
args = parser.parse_args()
with (ROOT / "dec-08-burst.tsv").open(newline="") as manifest:
    rows = list(csv.DictReader(manifest, delimiter="\t"))
matches = collect(args.source, {row["video_id"] for row in rows})
out = args.out
out.mkdir(parents=True, exist_ok=False)
parts = []
statuses = []
for row in rows:
    video = row["video_id"]
    number = int(row["number"])
    candidates = matches[video]
    distinct = {sha256(data).hexdigest(): (name, data) for name, data in candidates}
    title = f"{number:02d}. {row['title']}"
    intro = f'<a href="{escape(row["video_url"], quote=True)}">Original Short</a> · {escape(video)}'
    if len(distinct) != 1:
        status = "Missing source SRT" if not distinct else "Multiple different SRTs"
        body = "<p>" + escape(status) + "</p>"
        if distinct:
            body += "<ul>" + "".join(f"<li>{escape(name)}</li>" for name, _ in distinct.values()) + "</ul>"
    else:
        name, raw = next(iter(distinct.values()))
        try:
            srt, cues = normalize(raw)
        except (UnicodeDecodeError, ValueError) as error:
            status = f"Invalid source SRT: {error}"
            body = f"<p>{escape(status)}</p>"
        else:
            status = f"Normalized {len(cues)} cues"
            filename = f"{number:02d}-{video}.srt"
            (out / filename).write_text(srt, encoding="utf-8")
            body = f'<p><a href="{filename}">Normalized SRT</a> · {escape(name)}</p><ol>'
            body += "".join(f"<li><time>{escape(timing)}</time><div>{escape(text)}</div></li>" for timing, text in cues)
            body += "</ol>"
    statuses.append({"number": f"{number:02d}", "video_id": video, "status": status,
                     "source_paths": " | ".join(name for name, _ in candidates)})
    parts.append(f"<details><summary>{escape(title)}</summary><p>{intro}</p>{body}</details>")
with (out / "review-status.tsv").open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=statuses[0], delimiter="\t")
    writer.writeheader()
    writer.writerows(statuses)
ready = sum(row["status"].startswith("Normalized ") for row in statuses)
review = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>32 Chads | Transcript Review</title>
<style>
body{background:#190a0d;color:#fff0dc;font:18px/1.55 system-ui;margin:4vw auto;max-width:1040px;padding:0 20px}
a{color:#ffab9a}details{border-top:1px solid #86483e;padding:12px 0}summary{cursor:pointer}
li{margin-bottom:14px}li div{white-space:pre-wrap}time{font-size:.8em;color:#f2b4a7}
</style><main><h1>32 Chads · Transcript Review</h1>"""
review += f"<p>{ready} of 32 transcripts normalized. Select a title to inspect its cues.</p>" + "".join(parts) + "</main></html>"
(out / "index.html").write_text(review, encoding="utf-8")
print(f"{ready}/32 transcripts normalized. Review: {out / 'index.html'}")
