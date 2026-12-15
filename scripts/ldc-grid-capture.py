#!/usr/bin/env python3
"""Capture the post IDs rendered on Chad's profile in a separate browser profile."""
import argparse
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from time import sleep
from urllib.parse import urlsplit
from urllib.request import urlopen

PROFILE_URL = "https://www.instagram.com/latterdaychad/"
ANCHOR = "Deh6DULEZU4"
BASE = ("https://raw.githubusercontent.com/AntMerrill/backfire-tracking/main/"
        "docs/data/ldc-timeline/latterdaychad_timeline_2026-10-16.jsonl")
POST = re.compile(r"^/(?:(?:latterdaychad)/)?(?:p|reel)/([\w-]{5,32})/?$", re.ASCII | re.I)


class GridLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = {}

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = dict(attrs).get("href")
        if not href:
            return
        url = urlsplit(href)
        if url.netloc and url.netloc.lower() not in {"instagram.com", "www.instagram.com"}:
            return
        match = POST.fullmatch(url.path)
        if match:
            self.links[match[1]] = f"https://www.instagram.com{url.path}"


def links_from_html(html):
    parser = GridLinks()
    parser.feed(html)
    return parser.links


def baseline_ids():
    with urlopen(BASE, timeout=20) as response:
        data = response.read(2_000_000)
    digest = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if digest != "dc353bc60b3d352e00dd71ea8ae47604afc263f0":
        raise ValueError("the published baseline changed")
    ids = {json.loads(line)["shortcode"] for line in data.splitlines() if line.strip()}
    return ids | {"DdePda4xyAK", "DXQTcYlgZ5c"}


def capture(page, max_scrolls, pause):
    found = {}
    unchanged = 0
    for step in range(max_scrolls + 1):
        path = urlsplit(page.url).path.rstrip("/")
        if path != "/latterdaychad":
            return found, "left_profile"
        if page.get_by_text("Try Again Later", exact=True).first.is_visible():
            return found, "site_limited"
        before = len(found)
        main = page.locator('main, [role="main"]').first
        if main.count():
            found.update(links_from_html(main.inner_html(timeout=5_000)))
        if ANCHOR in found:
            return found, "anchor_seen"
        unchanged = 0 if len(found) > before else unchanged + 1
        if unchanged >= 6:
            return found, "grid_stalled"
        if step < max_scrolls:
            page.mouse.wheel(0, 650)
            sleep(pause)
    return found, "scroll_limit"


def save(outdir, found, known, status):
    date = datetime.now(timezone.utc)
    folder = outdir / date.strftime("%Y%m%dT%H%M%S.%fZ")
    folder.mkdir(parents=True, exist_ok=False)
    all_rows = [{"shortcode": code, "url": url} for code, url in found.items()]
    new_rows = [r for r in all_rows if r["shortcode"] not in known]
    for name, rows in (("observed.jsonl", all_rows), ("missing.jsonl", new_rows)):
        with (folder / name).open("x", encoding="utf-8") as out:
            for row in rows:
                print(json.dumps(row), file=out)
    summary = dict(status=status, anchor=ANCHOR, anchor_seen=ANCHOR in found,
                   observed=len(all_rows), missing_from_baseline=len(new_rows),
                   captured_at_utc=date.isoformat(), source=PROFILE_URL)
    (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    return folder, summary


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=Path("outputs/ldc-grid"))
    ap.add_argument("--profile", type=Path, default=Path.home() / ".local/share/ldc-grid-browser")
    ap.add_argument("--max-scrolls", type=int, default=150)
    args = ap.parse_args()
    if args.max_scrolls < 1:
        ap.error("--max-scrolls must be positive")
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        sys.exit("Playwright is not installed in this Python environment.")
    try:
        known = baseline_ids()
    except (OSError, ValueError) as exc:
        sys.exit(f"Baseline unavailable; no capture started: {exc}")
    try:
        with sync_playwright() as pw:
            context = pw.chromium.launch_persistent_context(
                str(args.profile.expanduser()), channel="chrome", headless=False)
            try:
                page = context.pages[0] if context.pages else context.new_page()
                response = page.goto(PROFILE_URL, wait_until="domcontentloaded", timeout=30_000)
                if response and response.status >= 400:
                    sys.exit(f"Instagram returned HTTP {response.status}; no capture started.")
                print("In Chrome, open Chad's grid (sign in normally if needed).", flush=True)
                input("When post tiles are visible, press Enter here. Ctrl-C cancels. ")
                if urlsplit(page.url).path.rstrip("/") != "/latterdaychad":
                    sys.exit("Chad's profile isn't open; no capture started.")
                page.mouse.move(550, 450)
                found, status = capture(page, args.max_scrolls, 1.25)
            finally:
                context.close()
    except (EOFError, KeyboardInterrupt):
        sys.exit("Stopped; no output written.")
    except Error as exc:
        sys.exit(f"Browser stopped; no output written: {exc}")
    if not found:
        sys.exit(f"No post links found ({status}); no output written.")
    path, summary = save(args.output, found, known, status)
    print(f"{status}: {summary['observed']} seen, {summary['missing_from_baseline']} not in baseline. {path}")
    if status != "anchor_seen":
        print("Partial capture: anchor not seen.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
