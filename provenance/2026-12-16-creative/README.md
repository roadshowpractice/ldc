# LDC creative assets — recovery snapshot 2026-12-16

Start with **AGENTS.md**, **CHAD-STYLE.md**, and **manifest.json**. This is a private, content-addressed asset library for future agents. The CSV is a flat index; the JSON holds all source aliases and provenance. No GitHub changes were made.

## Find before generating
```sh
python3 find_asset.py "flock"
python3 find_asset.py "crimson wall"
python3 find_asset.py "image-prompts"
sha256sum -c SHA256SUMS
```

Folders contain unique exact file bytes, with hash-prefixed filenames to avoid collisions. Same-looking images with different encodings/edits are not merged. Library creation timestamps are storage timestamps, not necessarily capture dates. Original source names and source URLs are preserved. Reuse only verified factual text; creative artwork is editorial/satirical.

## Restore an old package
```sh
python3 restore.py --package 32-chads-on-a-wall-handoff.tar /tmp/ldc-wall-restore
python3 restore.py --package ldc-midpoint-stills.zip /tmp/ldc-midpoint
python3 restore.py --repo roadshowpractice/roadshowpractice.github.io /tmp/ldc-pages-restore
```
These commands reconstruct the selected original relative paths, enabling offline galleries and rebuilds where original dependencies were included. They do not reproduce original tar/zip compression, timestamps or headers; the containers themselves remain in Library. Source archive member hashes and aliases are preserved. Recovered HTML/PDF may internally embed copies of images; those documents are preserved byte-for-byte. External links and unrelated website dependencies may require the original site.

## Installation handoff
Extract into a new staging directory, verify hashes, then copy the **contents** to a new `assets/creative` directory under the shared project or checkout, after verifying it is not already present. Do not replace an existing asset archive or publish it without explicit approval. A future robot should read AGENTS.md there before creating anything.

## Scope and limitations
- Entire owned Library listing (143 records including two virtual folders) reviewed; LDC-related titled assets, handoff packages and relevant records recovered. Generic old personal media, unrelated satire, credentials and tooling-only bundles excluded; related cross-project promo cards from the December 14 set retained as a set. Old unnamed media may contain unrecognized references and was not exhaustively inspected.
- The requested daystromjohn-wq/ldc now redirects to roadshowpractice/ldc (repository ID 1496998944). Relevant files recovered from that repo, AntMerrill/backfire-tracking (perl72/backfire-tracking had identical HEAD tree), roadshowpractice.github.io, bot-tracker, mimesis and dl_wm. The other installed repositories' HEAD trees were screened for matching names. No repo writes.
- 300 published turn stills plus the Library 300-turn collection; both byte variants are preserved when different. 32-Short project includes its selected previews, alternate previews, portraits, fonts, renderer and the two exact generator prompts.
- The precise original prompts for many image-generation calls, their seeds and model versions are not available in accessible saved files. Missing fields remain null. The previous style document contains draft language; its factual claims are not independently established by style recovery.
- Local laptop/USB, unavailable old chat attachments, nondefault Git branches, and unindexed/private repos not accessible in this run are outside scope. No assertion of total completeness beyond the scanned sources.
- Browser screenshots are captured records, not authentication of claims shown within them. Screenshot evidence crop ledger has 12 matched original checksums. Generated work and editorial composites are not documentary originals.
