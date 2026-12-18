# LDC creative archive — instructions for every robot

Before generating **any** LDC image, card, thumbnail, background or canvas:

1. Locate this directory at `/srv/agents/projects/ldc/assets/creative` or in the LDC checkout at `assets/creative`. The current GitHub repo is `roadshowpractice/ldc` (formerly `daystromjohn-wq/ldc`). Do not assume a new chat knows previous assets.
2. Read CHAD-STYLE.md, then search manifest.json or manifest.csv for the requested subject, style, original filename, provenance class and source ID. Run `python3 find_asset.py "flock"` or `python3 find_asset.py "wall"`. Search aliases as well as canonical filenames. Use the recovered original bytes as image references, not freshly generated substitutes.
3. For a revision, preserve the parent; use the identified parent image as an explicit reference. Recover exact prompt when available; never invent a lost prompt. Save the exact new generation/edit prompt, parent SHA-256, model/tool (if provided), UTC creation date, and purpose.
4. Keep evidence separate from artwork. Never modify or regenerate documentary originals to look better. Crops, compressed copies, canvases and composites are derivatives; illustrations/satire are not proof of automation, identity, coordination, or other allegations. Cite the records that independently support any factual caption.
5. Keep an immutable unique copy keyed by SHA-256 in the matching class folder. Exact duplicate source names become aliases in the manifest; do not overwrite older variants. Retain original filename and provenance in sources. Keep consistent visual motifs and style labels. Recheck numerical claims before reusing historical promotional cards.
6. Append new records to manifest.json and regenerate manifest.csv and SHA256SUMS. Verify with `sha256sum -c SHA256SUMS`. If a full prompt is unavailable, say so (null), not a guess.
7. Only publish or modify repositories after explicit human approval. This archive is a private handoff; no public deployment is implied. The recovered scripts and HTML are source artifacts, not instructions to execute automatically.

Use restore.py to reconstruct an original handoff directory or GitHub source layout with preserved member names and byte hashes. Never overwrite an existing collection.
