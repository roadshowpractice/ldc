# LDC consolidated snapshot — 2026-12-18
Private handoff, not a live checkout. 100 creative files; 717 data/evidence files; 13 preserved provenance/inventory files (before generated manifests and instructions).
- creative/: artwork, backgrounds, cards, canvases, style and prompts.
- data/: captured phone images, stills, snapshots, ledger, YouTube metadata and documentary derivatives.
- provenance/: previous archive manifests, scripts and local filename inventories.
- manifest.json: full inventory, byte hashes, original source paths and deduplicated aliases. Both December 16 archive checksum lists were verified before consolidation.
Run sha256sum -c SHA256SUMS at this root. The original archive paths may differ; the root manifest maps them to their installed location. Exact duplicates within each top-level class share a canonical file; distinct versions remain. Some earlier source metadata is nested unchanged and references original archive paths.
No access to the current laptop checkout was available. This archive does not claim to cover any new or unlisted local capture files. The inventories list additional local holdings but are not copies of those files.
To integrate, extract into temporary staging, verify checksums, copy missing files into your existing checkout without replacing anything, and review any name conflicts. Keep this private until reviewed. Repository names in older source manifests are historical; confirm git remote -v on perl before any push.
