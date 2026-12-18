# 32 Chads subtitle review

Give the script a directory containing the original project SRTs or a tar
archive of those files. The filenames or parent directories need to contain the
matching eleven-character YouTube ID.

```sh
python3 normalize-32-chads.py /path/to/original-srts
```

Open the generated `32-chads-transcript-review/index.html` to inspect each
video’s cues. A TSV records the source filename and result per video. The tool
normalizes UTF-8, Unicode composition, line endings, cue numbering, outer
whitespace and timestamp punctuation. It preserves the original cue times,
sequence, text, case and punctuation. It flags different files for the same
ID for review and leaves original files untouched. The source SRTs are supplied
separately.
