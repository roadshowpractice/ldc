# LDC evidence import — 2026-12-16

Private staging package, intended for review before any GitHub commit. 
Original phone captures have been preserved byte-for-byte, with separate collection dates and source links.
The December 4 contact sheets contain unrelated sensitive screens and are referenced in the manifest rather than copied into a repo. 
No source claims are independently established by the fact a screenshot was captured.

## Layout
- captures/iphone/YYYY-MM-DD/: original screenshots.
- data/snapshots/: source Instagram data.
- data/youtube/: source YouTube metadata and file manifest.
- data/evidence/: working ledger.
- derived/: reproducible website inventory export.
- manifest.json and SHA256SUMS: provenance and integrity.

## Review
Run `sha256sum -c SHA256SUMS` from this directory; compare files against the existing shared repository before merging. No overwrite of existing evidence without review. Keep private captures out of public GitHub. Store large originals on the shared vault if needed, commit only reviewed manifests. Creative assets have their own separate archive: ldc-creative-assets-2026-12-16.tar.gz.

The evidence base contains 2,394 October Instagram IDs, 146 further December IDs, 2 separately evidenced older IDs, and 119 YouTube IDs. Source metadata is not media. The JODER image is still not identified.
