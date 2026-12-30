#!/usr/bin/env python3
"""Create a deterministic ZIP of an OMEGA project directory."""
import argparse, hashlib, json, zipfile
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('project_dir',type=Path);ap.add_argument('output_zip',type=Path);args=ap.parse_args()
    root=args.project_dir.resolve();dest=args.output_zip.resolve()
    if not root.is_dir():raise SystemExit(f'Project directory not found: {root}')
    entries=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file() or p.resolve()==dest:continue
        if any(part in {'.git','.venv','node_modules','__pycache__','output'} for part in p.relative_to(root).parts):continue
        b=p.read_bytes();entries.append({'path':p.relative_to(root).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(root.rglob('*')):
            if p.is_file() and not any(part in {'.git','.venv','node_modules','__pycache__','output'} for part in p.relative_to(root).parts):
                z.write(p,Path(root.name)/p.relative_to(root))
    with zipfile.ZipFile(dest) as z:
        bad=z.testzip()
        if bad:raise SystemExit(f'ZIP integrity failure: {bad}')
    print(json.dumps({'archive':str(dest),'files':len(entries),'bytes':dest.stat().st_size,'integrity':'PASS'},indent=2))
if __name__=='__main__':main()
