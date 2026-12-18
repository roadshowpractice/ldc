"""Select the 32 captured Shorts using the archive's inclusive UTC window."""
from datetime import datetime, timezone
import csv
import json
from pathlib import Path
import sys

start = datetime.fromisoformat("2026-12-08T00:00:41+00:00")
end = datetime.fromisoformat("2026-12-08T00:39:57+00:00")
videos = {}
for source in sys.argv[1:]:
    for line in Path(source).read_text().splitlines():
        row = json.loads(line)
        if len(row) != 6 or not row[1]:
            continue
        video_id, publish, _, _, _, title = row
        timestamp = datetime.fromisoformat(publish).astimezone(timezone.utc)
        if start <= timestamp <= end:
            videos[video_id] = (timestamp, title)

ordered = sorted(videos.items(), key=lambda item: item[1][0])
if len(ordered) != 32 or ordered[0][1][0] != start or ordered[-1][1][0] != end:
    raise SystemExit(f"Expected 32 Shorts and both endpoints, found {len(ordered)}")
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
# Choose previews where the speaker is visible when the midpoint has an insert.
preview_by_video = {
    "uqRecRUsGA8": 1,
    "FaNyXa3RY04": 3,
    "sn04G-2mF-Y": 1,
    "SP2npIqdWFA": 3,
    "HCsOJJQCU1Q": 3,
}
writer.writerow(["number", "video_id", "release_utc", "title", "video_url", "frame_url"])
for index, (video_id, (timestamp, title)) in enumerate(ordered, 1):
    writer.writerow([index, video_id, timestamp.isoformat(), title,
                     f"https://www.youtube.com/shorts/{video_id}",
                     f"https://i.ytimg.com/vi/{video_id}/{preview_by_video.get(video_id, 2)}.jpg"])
