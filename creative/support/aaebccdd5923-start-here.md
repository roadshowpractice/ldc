# 32 Chads on a Wall

The finished poster and its rebuild project are in `artwork/32-chads-on-a-wall/`.
That directory can be copied to the LDC repo as a unit. The package also contains
the earlier lone-broadcaster edit, the original wall and red-chrome style
references, the user’s revision notes, and both image-generation prompts.

## How the poster was made

1. The saved Backfire Tracking report supplied the inclusive release window
   00:00:41–00:39:57 UTC on December 8, 2026. It was 4:00–4:40 p.m. Pacific
   on December 7. The report counts 37 Shorts for the whole UTC day and
   32 in this window.
2. Two result pages from the public @LatterDayChad Shorts tab supplied video
   IDs in channel order. `provenance/` retains the two ordered ID lists,
   the parser used to extract them, and the report snapshot. The project
   includes the two public watch-page metadata extracts. The timestamps came
   from each watch page’s YouTube player metadata `publishDate`.
3. `select-burst.py` filters by those timestamps and requires 32 distinct
   video IDs and both window endpoints. `dec-08-burst.tsv` records the
   original video link, timestamp, title and exact preview URL for every tile.
4. The poster uses YouTube numbered preview JPEGs, one per verified video.
   The middle preview was the default. Five tiles use an earlier or later
   preview to show the speaker more clearly. See `alternate-frames/` for the
   candidates and `portraits/` for the separate full-height YouTube previews.
5. Image generation supplied the empty crimson wall. `render-wall.py` adds
   the title, dates and 32 chronological tiles in two rows. It crops the
   side bars from the JPEGs and scales the crops without retouching faces.
   The lone-broadcaster image is included as a companion piece.

## Rebuild offline

From the extracted archive root, with Python 3 and Pillow 13.0.0 available:

```sh
sha256sum -c SHA256SUMS
cd artwork/32-chads-on-a-wall
python3 select-burst.py public-dates-page-1.jsonl public-dates-page-2.jsonl > /tmp/32-chads-burst.tsv
cmp dec-08-burst.tsv /tmp/32-chads-burst.tsv
python3 render-wall.py \
  --display-font ../../fonts/DejaVuSerif-Bold.ttf \
  --label-font ../../fonts/DejaVuSansMono.ttf \
  --output /tmp/32-chads-rebuilt.png
cmp 32-chads-on-a-wall.png /tmp/32-chads-rebuilt.png
```

The project was captured and assembled on December 14, 2026 Pacific. The archive
preserves derived channel ID lists and date records for the rebuild.
