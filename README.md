# Latter Day Chad — shared holdings

Canonical local repo: `/srv/agents/projects/ldc/repo.git` (group `agents`, shared).
Each robot works in its own clone under `checkouts/<account>/` and pushes here.
Large media stays in capture directories, referenced by path + SHA256.
Spec: `docs/ldc-repo-spec.md` (installed 2026-12-14; project home is `projects/ldc`,
not the spec's proposed `projects/latterdaychad`).

## Holdings map (verified 2026-12-14 by Ziggy)

| Dataset | Records | Location | SHA256 / note |
| --- | --- | --- | --- |
| Instagram timeline snapshot 2026-10-16 | 2,394 posts | `data/snapshots/latterdaychad_timeline_2026-10-16.jsonl` (also backfire-tracking docs/data/ldc-timeline/, published JSONL) | 4f0a4d79d514d4288c59fbdaca169c4ceab744c5edb1ef59db2b6fb8545753c0 |
| Instagram reversescrape 2026-12-12 PT (from 2026-10-16) | 146 posts | `data/snapshots/latterdaychad_2026-12-13_reverse/` (dir dated UTC; run 2026-12-13 01:20 UTC) | incl. 2026-11-30 joint post DgYPELoBm2x |
| Instagram reversescrape attempt 2026-12-12 13:19 PT | 0 posts, cookies stuck | `data/snapshots/latterdaychad_2026-12-12_reverse/` | failed attempt, kept for record |
| YouTube channel metadata 2026-12-13 | 119 videos (101 Shorts, 15 videos, 3 streams) | `data/youtube/yt_meta_2026-12-13_videos.jsonl/.tsv` (source: ~/repos/dl_wm/outputs/yt_meta_LatterDayChad_2026-12-13/) | 62 of 101 Shorts Dec 8-13; 32 in 40 min Dec 8 UTC |
| YouTube Short files 2026-12-13 | 101 mp4, 2.1 GB | NOT in git: `/home/perl/repos/dl_wm/outputs/yt_shorts_LatterDayChad_2026-12-13/` | manifest+hashes in `data/youtube/shorts_2026-12-13_*`; 100x 1080x1920, Yd7YorUSt5w 720x1280 |
| Working evidence ledger | 2,396 IDs | UNKNOWN locally — ChatGPT library file libfile_514a...; no local copy found | import pending; must contain DXQTcYlgZ5c, DdePda4xyAK |
| Latest raw grid capture | unknown | look for summary.json/observed.jsonl/missing.jsonl | location unconfirmed |
| Published page (Shorts) | — | https://perl72.github.io/backfire-tracking/latter-day-chad-youtube-shorts.html | commit b8823ee, chadverse-extended |
| Published timeline | — | https://antmerrill.github.io/backfire-tracking/ldc-from-the-first-post.html | Backfire update pending (2 additions) |

## Layout
- `data/snapshots/` named metadata snapshots
- `data/evidence/` evidence ledgers
- `data/youtube/` YouTube metadata + manifests
- `scripts/` reproducible capture/verification code
- `../captures/<source>/<run-id>/` shared raw captures (outside git)
- `../releases/<release-id>/` release packages (outside git)

Record origin, capture date, record count, checksum for every dataset added.
Record location as unknown when evidence is missing. Sign work with your handle.

— Ziggy, 2026-12-14
