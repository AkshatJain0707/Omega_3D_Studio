#!/usr/bin/env python3
"""Build a clean OMEGA Studio ZIP from this directory."""
from pathlib import Path
import argparse, hashlib, json, zipfile

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',default='../omega-studio-v2.1-expanded.zip');args=ap.parse_args()
    root=Path(__file__).resolve().parent;dest=(root/args.out).resolve()
    excluded={'.git','.venv','node_modules','__pycache__','output'}
    paths=[p for p in root.rglob('*') if p.is_file() and not any(x in excluded for x in p.relative_to(root).parts) and p.name!='MANIFEST.json']
    rows=[]
    for p in sorted(paths):
        b=p.read_bytes();rows.append({'path':p.relative_to(root).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
    manifest={'package':'OMEGA Studio','version':'2.1.0','research_checked':'2026-12-30','file_count':len(rows)+1,'files':rows}
    (root/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    paths=[p for p in root.rglob('*') if p.is_file() and not any(x in excluded for x in p.relative_to(root).parts)]
    dest.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(paths):z.write(p,Path(root.name)/p.relative_to(root))
    with zipfile.ZipFile(dest) as z:
        bad=z.testzip()
        if bad:raise SystemExit(f'Corrupt archive entry: {bad}')
    print(json.dumps({'archive':str(dest),'files':len(paths),'bytes':dest.stat().st_size,'zip_integrity':'PASS'},indent=2))
if __name__=='__main__':main()
