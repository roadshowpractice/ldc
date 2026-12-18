#!/usr/bin/env python3
"""Reconstruct package members or repo paths from the deduplicated byte store."""
import argparse, hashlib, json, pathlib, shutil
root=pathlib.Path(__file__).resolve().parent
m=json.loads((root/'manifest.json').read_text())
p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--package');g.add_argument('--repo');g.add_argument('--library',action='store_true');p.add_argument('output',type=pathlib.Path);a=p.parse_args()
out=a.output.resolve()
if out.exists():p.error('Output must not exist (avoids overwrite)')
items={}
for e in m['assets']:
    for s in e['sources']:
        n=None
        if a.package and s.get('container')==a.package:n=s['member']
        if a.repo and s.get('repository')==a.repo:n=s['repo_path']
        if a.library and s['type']=='library' and not s.get('container'):n=s['library_path'].lstrip('/')
        if n:
            rel=pathlib.PurePosixPath(n)
            if rel.is_absolute() or '..' in rel.parts:raise ValueError(n)
            if n in items and items[n]['sha256']!=e['sha256']:raise ValueError('Conflict '+n)
            items[n]=e
if not items:p.error('No matching records')
for n,e in items.items():
    src=root/e['path']
    if hashlib.sha256(src.read_bytes()).hexdigest()!=e['sha256']:raise ValueError('Hash mismatch '+str(src))
    dst=out/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
print(f'Restored {len(items)} files to {out}')
