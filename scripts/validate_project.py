#!/usr/bin/env python3
"""Strict OMEGA project manifest validator. Standard library only."""
import argparse, json, math, sys
from pathlib import Path
VALID_BACKENDS={"web-webgl","web-webgpu","blender","hybrid","plan"}
VALID_TONE_MAPS={"AgX","Neutral","ACES"}
VALID_ROUTES={"PROCEDURAL","ASSET","PRE-RENDERED","DATA-DERIVED","PLACEHOLDER"}
VALID_SOUNDS={"drone","whoosh","chime","ambience","music","dialogue","foley","custom"}

def finite_number(x): return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)
def check(p):
    errors=[]
    if not isinstance(p,dict): return ["manifest root must be an object"]
    required=("title","fps","width","height","duration","shots")
    for k in required:
        if k not in p: errors.append(f"missing {k}")
    if errors: return errors
    if not isinstance(p['title'],str) or not p['title'].strip(): errors.append('title must be a non-empty string')
    for k,minimum in (("fps",12),("width",64),("height",64)):
        if not isinstance(p[k],int) or isinstance(p[k],bool) or p[k]<minimum: errors.append(f"{k} must be an integer >= {minimum}")
    if not finite_number(p['duration']) or p['duration']<=0: errors.append('duration must be a finite number > 0')
    if not isinstance(p['shots'],list) or not p['shots']: return errors+["shots must be a non-empty array"]
    render=p.get('render',{})
    if not isinstance(render,dict): errors.append('render must be an object'); render={}
    if render.get('backend') not in (None,*VALID_BACKENDS): errors.append(f"invalid render.backend: {render.get('backend')}")
    if render.get('tone_mapping') not in (None,*VALID_TONE_MAPS): errors.append(f"invalid render.tone_mapping: {render.get('tone_mapping')}")
    style=p.get('style',{})
    if not isinstance(style,dict): errors.append('style must be an object'); style={}
    cadence=style.get('cadence_fps')
    if cadence is not None and (not isinstance(cadence,int) or not 1<=cadence<=p['fps']): errors.append('style.cadence_fps must be an integer between 1 and fps')
    seen=set(); cursor=0.0
    for n,s in enumerate(p['shots']):
        if not isinstance(s,dict): errors.append(f'shots[{n}] must be an object'); continue
        sid=s.get('id',f'#{n}')
        if not isinstance(sid,str) or not sid: errors.append(f'shots[{n}].id must be non-empty'); sid=f'#{n}'
        if sid in seen: errors.append(f'{sid}: duplicate id')
        seen.add(sid)
        for k in ('start','end'):
            if k not in s or not finite_number(s[k]): errors.append(f'{sid}: {k} must be a finite number')
        if not isinstance(s.get('purpose'),str) or not s['purpose'].strip(): errors.append(f'{sid}: purpose is required')
        if 'start' not in s or 'end' not in s or not finite_number(s.get('start')) or not finite_number(s.get('end')): continue
        if abs(s['start']-cursor)>1e-6: errors.append(f'{sid}: gap or overlap; expected start {cursor}, got {s["start"]}')
        if s['end']<=s['start']: errors.append(f'{sid}: end must be greater than start')
        cursor=s['end']
        cam=s.get('camera')
        if not isinstance(cam,dict): errors.append(f'{sid}: camera object required'); continue
        for k in ('from','to','target'):
            v=cam.get(k)
            if not isinstance(v,list) or len(v)!=3 or not all(finite_number(x) for x in v): errors.append(f'{sid}: camera.{k} must be 3 finite numbers')
        if not finite_number(cam.get('lens_mm')) or cam['lens_mm']<=0: errors.append(f'{sid}: camera.lens_mm must be > 0')
        if 'fstop' in cam and (not finite_number(cam['fstop']) or cam['fstop']<=0): errors.append(f'{sid}: camera.fstop must be > 0')
    if finite_number(p['duration']) and abs(cursor-p['duration'])>1e-6: errors.append(f'shots end at {cursor}s but duration is {p["duration"]}s')
    for n,a in enumerate(p.get('audio',[])):
        if not isinstance(a,dict): errors.append(f'audio[{n}] must be an object'); continue
        st,en=a.get('start'),a.get('end')
        if not finite_number(st) or not finite_number(en) or not 0<=st<en<=p['duration']: errors.append(f'audio[{n}]: invalid timing')
        if a.get('sound') not in VALID_SOUNDS: errors.append(f'audio[{n}]: unknown sound {a.get("sound")}')
        az=a.get('azimuth')
        if not isinstance(az,list) or len(az)!=2 or not all(finite_number(x) for x in az): errors.append(f'audio[{n}]: azimuth must be [start_deg,end_deg]')
        if 'gain' in a and (not finite_number(a['gain']) or a['gain']<0): errors.append(f'audio[{n}]: gain must be finite and >= 0')
    for n,a in enumerate(p.get('assets',[])):
        if not isinstance(a,dict): errors.append(f'assets[{n}] must be an object'); continue
        for k in ('name','source','licence'):
            if not isinstance(a.get(k),str) or not a[k].strip(): errors.append(f'assets[{n}]: {k} is required')
        if a.get('route') not in (None,*VALID_ROUTES): errors.append(f'assets[{n}]: invalid route')
    return errors

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('manifest',type=Path); args=ap.parse_args()
    try: p=json.loads(args.manifest.read_text(encoding='utf-8'))
    except Exception as exc: print(f'ERROR: cannot read JSON: {exc}',file=sys.stderr); return 2
    errors=check(p)
    print('\n'.join(errors) if errors else 'OK: manifest valid')
    return 1 if errors else 0
if __name__=='__main__': raise SystemExit(main())
