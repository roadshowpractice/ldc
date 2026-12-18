# Latter Day Chad shared repository

**Install this definition at `/srv/agents/ldc-repo.md` on the Lenovo.** The proposed project home is `/srv/agents/projects/latterdaychad/`. The paths below define the intended layout. Initial setup and imports are pending.

## Where the work lives

| Path | Contents |
| --- | --- |
| `/srv/agents/projects/latterdaychad/repo.git` | Canonical local Git repository. All authorized robot accounts can fetch, create branches, and push their work here. |
| `/srv/agents/projects/latterdaychad/checkouts/<account>/` | Working clones for `perl`, `claude`, `opie`, and other authorized accounts. Each account edits in its own clone and shares changes by pushing to the canonical repository. |
| `/srv/agents/projects/latterdaychad/captures/<source>/<run-id>/` | Shared raw capture files, run summaries, and media. Use a distinct run directory for each capture and record its completion status. |
| `/srv/agents/projects/latterdaychad/releases/<release-id>/` | Shared release packages, including proposed Backfire changes and their verification records. |
| [AntMerrill/backfire-tracking](https://github.com/AntMerrill/backfire-tracking) | GitHub repository for the public site. Its [LDC timeline](https://antmerrill.github.io/backfire-tracking/ldc-from-the-first-post.html) is the publication destination. |

Inside Git, use `README.md` as the map, `data/snapshots/` for named metadata snapshots, `data/evidence/` for evidence ledgers, and `scripts/` for reproducible capture and verification code. Keep large files in the shared capture directory and reference them by path and checksum where available. Record each dataset’s origin, capture date, record count, and checksum next to its entry in the README. Record the file location as unknown when the evidence for it is missing.

## Shared Linux access

- Use a project group for the authorized accounts. `ldc-agents` is the proposed name. Include `hogan` as human operator and `perl`, `claude`, and `opie` as robot accounts once their local identities are confirmed. Groot handles the initial group and filesystem setup.
- Give this group read, write, and directory traversal access in the canonical repo, captures, and release directories. Use setgid directories and inheritable ACLs to carry group access to new files. Initialize the bare Git repo with group sharing so Git creates group-writable repository files.
- Verify access under the actual accounts. Have one robot create a temporary branch and a sample file in a test capture directory. Have a different robot fetch and push to that branch, then read and update the file. Repeat for any remaining account and clean up the test items when done. Verify that normal tasks run under the robot account without sudo.
- Keep work-in-progress changes in the account’s working clone. Give each job its own branch or run directory. Keep GitHub credentials with the account that owns them. Local shared write access and remote publication access are managed independently.

## Starting data

| Record | Verified location and status |
| --- | --- |
| October 16 snapshot, **2,394 posts** | Confirmed on the laptop at `/home/perl/repos/backfire-tracking/docs/data/ldc-timeline/latterdaychad_timeline_2026-10-16.jsonl`. Also available as the [published JSONL](https://antmerrill.github.io/backfire-tracking/data/ldc-timeline/latterdaychad_timeline_2026-10-16.jsonl). Copy it into `data/snapshots/` and verify the row count and checksum against the source. |
| Working evidence ledger, **2,396 IDs** | [ldc-evidence-ledger.jsonl](https://chatgpt.com/library?file_id=libfile_514a36519b588191b1dd57a1a2d18a77&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25). No local copy was found in Hogan’s or Perl’s Downloads. Import it into `data/evidence/` and verify that it contains `DXQTcYlgZ5c` and `DdePda4xyAK`. |
| Latest raw grid capture | Location and completion are unknown. The default run layout is `outputs/ldc-grid/<run-id>/` relative to the launch directory. Look for the matching `summary.json`, `observed.jsonl`, and `missing.jsonl` before recording a new capture count. |
| Backfire checkout under `/srv` | The only checkout identified with the Backfire remote was in Chromie’s archive under `/srv/agents/archive/2026-12-05/`. The active publishing checkout and its authorized GitHub account still need to be identified. |

## Publishing to Backfire

Prepare the release in the shared project and record the exact source data, files changed, and intended Backfire URL. Work against the current Backfire source using a checkout whose publishing remote and account have been verified. Keep the dated October JSONL and its download URL when adding the two separately documented posts. GitHub Pages is the publication check. Record the deployed commit, live URL, and the date the changes were verified on the public page.

The two additions are already described on the [separate archive update page](https://ldc-archive-update.sandyspruce3.chatgpt.site/). The Backfire timeline update remains pending.
