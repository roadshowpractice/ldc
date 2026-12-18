# LDC October snapshot recovery

**Recovered and placed in the shared LDC project.** The Lenovo transcript confirms the move and lists the file at:

```text
/srv/agents/projects/ldc/data/snapshots/latterdaychad_timeline_2026-10-16.jsonl
```

This is the **October 16 snapshot of 2,394 Instagram posts**, covering November 24, 2023 through October 15, 2026 UTC. The file has one row per post with its Instagram ID, timestamps, listed collaborators, and accounts credited in the caption. The [published timeline](https://antmerrill.github.io/backfire-tracking/ldc-from-the-first-post.html) is the browser-readable view.

## Source and verification

The two archived files, under `work/live` and `work/repo/docs`, both had **2,394 rows** and identical SHA-256 checksums before the move. The terminal’s total of **4,788** is the sum of the two copies.

- **Moved into the project:** the `work/live` copy.
- **Retained backup:** `/srv/agents/archive/2026-12-05/chromie_home/Desktop/agents/2026-11-13/chromie/fetch_request_C/work/repo/docs/data/ldc-timeline/latterdaychad_timeline_2026-10-16.jsonl`.
- **SHA-256:** `4f0a4d79d514d4288c59fbdaca169c4ceab744c5edb1ef59db2b6fb8545753c0`.

The checksums were recorded before the move. The terminal confirmed the destination by listing it afterward. Shared write access by the robot accounts was outside this recovery check.

## Still to locate or import

- The [2,396-ID working evidence ledger](https://chatgpt.com/library?file_id=libfile_514a36519b588191b1dd57a1a2d18a77&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25) contains the two additional IDs, `DXQTcYlgZ5c` and `DdePda4xyAK`. Its import into the shared project has not been confirmed.
- The archive search found no saved summary from the fresh grid capture. Its results are still unknown.
