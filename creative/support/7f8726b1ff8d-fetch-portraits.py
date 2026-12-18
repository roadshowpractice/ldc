"""Save YouTube's full-height Short previews alongside the numbered stills."""
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

from PIL import Image

root = Path(__file__).resolve().parent
portraits = root / "portraits"
portraits.mkdir(exist_ok=True)

def fetch(source):
    video_id = source.stem[3:]
    url = f"https://i.ytimg.com/vi/{video_id}/oar2.jpg"
    with urlopen(url, timeout=25) as response:
        data = response.read()
    with Image.open(BytesIO(data)) as picture:
        if picture.format != "JPEG" or picture.width / picture.height > 0.75:
            raise ValueError(f"Expected portrait preview for {video_id}, got {picture.size}")
        picture.load()
    (portraits / source.name).write_bytes(data)

with ThreadPoolExecutor(max_workers=12) as pool:
    list(pool.map(fetch, sorted((root / "frames").glob("*.jpg"))))
