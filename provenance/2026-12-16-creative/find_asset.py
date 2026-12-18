#!/usr/bin/env python3
"""Search the manifest, including original filenames, URLs, style and IDs."""
import json, pathlib, argparse
p=argparse.ArgumentParser(); p.add_argument('query',nargs='+'); p.add_argument('--class',dest='kind'); a=p.parse_args()
m=json.loads(pathlib.Path(__file__).with_name('manifest.json').read_text())
for e in m['assets']:
    if a.kind and a.kind!=e['provenance_class']: continue
    if all(q.casefold() in json.dumps(e,ensure_ascii=False).casefold() for q in a.query):
        print(f"{e['path']}  [{e['provenance_class']}]")
        for s in e['sources']:print(f"  {s['original_name']} — {s['url']}")
