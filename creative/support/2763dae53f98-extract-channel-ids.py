"""Extract Shorts IDs in page order from a public YouTube channel response."""
import argparse
import json
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("page", type=Path)
args = parser.parse_args()
response = args.page.read_text()
marker = "var ytInitialData = "
if marker in response:
    data = json.JSONDecoder().raw_decode(response.split(marker, 1)[1])[0]
else:
    data = json.loads(response)
pattern = r"shorts-shelf-item-([A-Za-z0-9_-]{11})"
for video_id in dict.fromkeys(re.findall(pattern, json.dumps(data))):
    print(video_id)
