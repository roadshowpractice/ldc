"""Fetch public YouTube watch metadata for the supplied video IDs."""
import concurrent.futures
import json
import sys
from urllib.request import urlopen


def fetch(video_id):
    try:
        with urlopen(f"https://www.youtube.com/watch?v={video_id}", timeout=20) as response:
            page = response.read().decode()
        raw = page.split("var ytInitialPlayerResponse = ", 1)[1]
        player = json.JSONDecoder().raw_decode(raw)[0]
        metadata = player.get("microformat", {}).get("playerMicroformatRenderer", {})
        return [
            video_id,
            metadata.get("publishDate"),
            metadata.get("uploadDate"),
            player.get("playabilityStatus", {}).get("status"),
            len(player.get("streamingData", {}).get("formats", [])),
            player.get("videoDetails", {}).get("title"),
        ]
    except (OSError, ValueError, IndexError) as error:
        return [video_id, str(error)]


if len(sys.argv) < 2:
    raise SystemExit("Usage: python3 check-public-dates.py VIDEO_ID [VIDEO_ID ...]")
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
    for record in pool.map(fetch, sys.argv[1:]):
        print(json.dumps(record), flush=True)
