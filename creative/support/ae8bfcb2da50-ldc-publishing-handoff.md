# Latter Day Chad publishing handoff

**Publish to the existing [Backfire Tracking website](https://antmerrill.github.io/backfire-tracking/).** The live timeline still shows the October grid snapshot, **2,394 posts through October 15, 2026 UTC**. The verified evidence ledger contains **2,396 unique post IDs**. The difference is two records already backed by separate evidence. The fresh capture’s total and date coverage are pending review of its output.

This handoff uses the file manager and GitHub in a browser. It can be carried out with an existing GitHub web session that has permission to write to the repository.

## What we have and where it is

| Item | Location and status |
| --- | --- |
| Live site and timeline | [Backfire index](https://antmerrill.github.io/backfire-tracking/) · [Latter Day Chad, from the first post](https://antmerrill.github.io/backfire-tracking/ldc-from-the-first-post.html) |
| Published October snapshot | [Public JSONL](https://antmerrill.github.io/backfire-tracking/data/ldc-timeline/latterdaychad_timeline_2026-10-16.jsonl) · [README and checksum in GitHub](https://github.com/AntMerrill/backfire-tracking/tree/main/docs/data/ldc-timeline). Preserve this dated snapshot and its download URL. |
| Evidence ledger with 2,396 IDs | [ldc-evidence-ledger.jsonl](https://chatgpt.com/library?file_id=libfile_514a36519b588191b1dd57a1a2d18a77&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25). This is the working evidence file. It includes 104 rows with October 17 owner evidence and 1,232 rows with recorded owners from other accounts. Those are evidence counts on existing rows. |
| Capture code | [ldc-grid-capture.py](https://chatgpt.com/library?file_id=libfile_a1ef5c9d15e08191803d6c3290e9176e&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25). The default output path is relative to the folder where the script was run. |
| Fresh capture on the laptop | Look for `outputs/ldc-grid/<UTC-stamped run>/` or the folder selected with `--output`. Collect `summary.json`, `observed.jsonl` and `missing.jsonl` from the same run. The latest run files weren’t available for this handoff. |
| Local vaults | Check for dated captures after October 15, original October 17 owner evidence, and any separate record of B7’s post status. The vault contents and mount locations still need to be checked on the laptop. |
| Working Pages and saved repo archive | [LDC holdings](https://chatgpt.com/space/page_6b1df84d09808191bf723f2f43256f4c) · [LDC evidence](https://chatgpt.com/space/page_c208f1bb58cc8191b5bd3bd92e955f51) · [Backfire Tracking](https://chatgpt.com/space/page_6b1ce177e2648191832569a68ecf769d) · [backfire-tracking.tar.gz](https://chatgpt.com/library?file_id=libfile_afe3c201bdc081918068af821b023a68&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25). Use current GitHub files as the basis for release edits. |
| Facebook link supplied for this handoff | [Facebook share link](https://www.facebook.com/share/1AAzL82fEq/). Its target and public visibility could not be verified. In Facebook, open it and record the author or Page, post date, and direct post link before citing it. If it’s intended for sharing the update, use the verified Backfire timeline URL once the site is updated. |

Related work is already linked from the public index. [The LDC Basepoint](https://antmerrill.github.io/backfire-tracking/ldc-basepoint.html) · [Who went first](https://antmerrill.github.io/backfire-tracking/who-went-first.html) · [Two names, one grid](https://antmerrill.github.io/backfire-tracking/congruence.html)

## The two additions to the October snapshot

| Shortcode | Recorded date and provenance |
| --- | --- |
| `DXQTcYlgZ5c` | April 18, 2026, 01:34:57 UTC. B7, recorded uploader `latterdayavenger`. Recorded on Chad’s October 4 grid and absent from the October 16 export. [Group-post data](https://github.com/AntMerrill/backfire-tracking/blob/main/docs/data/who-went-first/group_posts.csv) · [Grid observation](https://github.com/AntMerrill/backfire-tracking/blob/main/docs/data/who-went-first/ldc_posts_tied_to_ballard.csv) |
| `DdePda4xyAK` | September 19, 2026, 14:50:24 UTC. The October 17 `timballard89` capture records Ballard as owner and Chad as a listed collaborator. [Evidence ledger](https://chatgpt.com/library?file_id=libfile_514a36519b588191b1dd57a1a2d18a77&account_id=422c09f3-6f9d-4c4f-875a-3aa573aedf25) |

## Find the fresh run without a terminal

1. On the laptop, open the file manager under the account that ran the capture. In the project folder, open `outputs/ldc-grid/` and choose the latest UTC-stamped folder. If the launch used a different output folder, search your home folder for the exact filename `observed.jsonl`. Open the newest matching folder and check for the other two files next to it. For vault copies, open the mounted drive from the file manager sidebar and search there.
2. Copy the three files together for review. Read `summary.json` for the save time, status, observed IDs, unmatched IDs and anchor flag. The anchor `Deh6DULEZU4` gives overlap with October. A stalled or stopped run can yield useful partial observations.
3. Compare `observed.jsonl` by case-sensitive shortcode against the **full 2,396-ID set**. Verify that the difference matches `missing.jsonl` and that the summary counts match the files. Grid sightings provide shortcodes and links. Check source post metadata for posting dates and roles before adding them to the public timeline. Report how many new IDs the run observed and how many are verified as posted after October 15 as separate numbers.

## Get it onto the website

1. **Prepare one release package.** Update [`docs/index.html`](https://github.com/AntMerrill/backfire-tracking/blob/main/docs/index.html) and [`docs/ldc-from-the-first-post.html`](https://github.com/AntMerrill/backfire-tracking/blob/main/docs/ldc-from-the-first-post.html). Keep the live URL. Add a date-labeled coverage summary and a public table for the two additions with their source links. Update the index blurb and social descriptions. Label the October charts and card as snapshot figures. State that 1,227 October records list another collaborator, while 1,700 have a populated collaborator field. Describe B7 by the two dated observations unless separate evidence supports a deletion claim.
2. **Put the data beside the HTML.** Preserve the original October JSONL and checksum. For two rows, the public HTML table can ship on its own. If including a download, add a dated metadata-only file and its SHA-256 under `docs/data/ldc-timeline/`. Keep raw captures and vault files in the working collection. If fresh results are ready at review time, include them in their own dated update with the verified numbers. The first release can go live while the fresh run is being assessed.
3. **Use GitHub in the browser.** Open [the repository](https://github.com/AntMerrill/backfire-tracking) signed in as a user with write access. Use the branch selector to create `ldc-publication-update` from `main`. On that branch, use the pencil to edit the two HTML files and **Add file → Upload files** from the data directory if adding a download. Open a pull request into `main`, review the diff, then merge from the authorized account. Confirm the deployment source in [Settings → Pages](https://github.com/AntMerrill/backfire-tracking/settings/pages). The connected account can read the repo and currently lacks write access.
4. **Confirm the release.** Check the GitHub Pages deployment in [Actions](https://github.com/AntMerrill/backfire-tracking/actions). Open the public index and timeline in a private window. Check the coverage wording, the original data link, both posts’ source links, and any new download and checksum. Check the page on mobile. Record the live URL, deployed commit, and date on the holdings Page. Share the timeline URL after the public check.

### Public copy to start from

> The October 16, 2026 grid capture documents 2,394 posts through October 15. Separate sources document two additional posts, dated April 18 and September 19, bringing the evidence ledger to 2,396 unique post IDs. The original October dataset remains available below. A fresh grid capture is being reviewed.

Use the last sentence while the fresh-run result remains pending. Once it clears review, give its capture date, coverage and verified additions explicitly.
