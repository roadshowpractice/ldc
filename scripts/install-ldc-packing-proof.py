#!/usr/bin/env python3
"""Install the packing proof in an LDC checkout and copy session screenshots."""
import argparse
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote

START = "<!-- DESKTOP-EVIDENCE:START -->"
END = "<!-- DESKTOP-EVIDENCE:END -->"
# The attached push screenshot is embedded. The other two show authentication.
SKIP = {
    "Screenshot_2026-12-14_15-06-15.png",
    "Screenshot_2026-12-14_15-07-56.png",
    "Screenshot_2026-12-14_15-56-25.png",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("desktop", type=Path, nargs="+")
    parser.add_argument("--date", default="2026-12-14")
    args = parser.parse_args()

    source = Path(__file__).with_name("ldc-packing-proof.html")
    if not source.is_file():
        source = source.parent / "docs" / source.name
    page = source.read_text(encoding="utf-8")
    if page.count(START) != 1 or page.count(END) != 1:
        parser.error("The HTML template is missing its screenshot markers.")
    if not (args.checkout / ".git").exists():
        parser.error(f"Expected an LDC checkout at {args.checkout}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.date):
        parser.error("Use YYYY-MM-DD for --date.")

    docs = args.checkout / "docs"
    docs.mkdir(exist_ok=True)
    gallery = []
    for desktop in args.desktop:
        try:
            files = sorted(desktop.iterdir())
        except OSError as error:
            print(f"Could not read {desktop}: {error}")
            continue
        for path in files:
            if (
                not path.name.casefold().startswith("screenshot")
                or args.date not in path.name
                or path.suffix.casefold() not in {".png", ".jpg", ".jpeg", ".webp"}
                or path.name in SKIP
                or path.is_symlink()
                or not path.is_file()
            ):
                continue
            # Keep equally named screenshots from different desktops distinct.
            account = desktop.resolve().parent.name
            relative = Path("packing-evidence") / account / path.name
            destination = docs / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            try:
                shutil.copyfile(path, destination)
            except OSError as error:
                print(f"Could not copy {path}: {error}")
                continue
            label = escape(f"{account} Desktop • {path.name}")
            url = quote(relative.as_posix())
            gallery.append(
                f'<figure><a href="{url}"><img src="{url}" alt="{label}" '
                f'loading="lazy"></a><figcaption>{label}</figcaption></figure>'
            )

    prefix, remainder = page.split(START)
    _, suffix = remainder.split(END)
    section = ""
    if gallery:
        section = "\n<h3>Additional desktop screenshots</h3>\n"
        section += "<p>Collected by filename and date. Contents have not been verified.</p>\n"
        section += "\n".join(gallery)
    output = docs / source.name
    output.write_text(f"{prefix}{START}{section}\n{END}{suffix}", encoding="utf-8")
    print(f"Installed {output}")
    print(f"Copied {len(gallery)} additional screenshot(s). Original files were kept.")


if __name__ == "__main__":
    main()
