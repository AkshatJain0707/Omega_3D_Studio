#!/usr/bin/env python3
"""OMEGA automated screening suite. Requires NumPy and Pillow.
Metrics are diagnostics, not artistic or photosensitive-safety certification.
Usage: python scripts/qa_suite.py project.json frames_dir [mix.wav] [--report qa.json]
"""
import argparse, json, math, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, UnidentifiedImageError
from validate_project import check as check_manifest

def luma(rgb):
    return rgb @ np.array([0.2126,0.7152,0.0722],dtype=np.float32)

def laplacian_variance(y):
    if y.shape[0]<3 or y.shape[1]<3: return 0.0
    lap=-4*y[1:-1,1:-1]+y[:-2,1:-1]+y[2:,1:-1]+y[1:-1,:-2]+y[1:-1,2:]
    return float(lap.var())

def check_frames(frame_dir,project):
    fails,warns=[],[];fps=project['fps'];expected=round(project['duration']*fps)
    files=sorted(Path(frame_dir).glob('f*.png'))
    if len(files)!=expected: fails.append(f'frame count {len(files)} != expected {expected}')
    if not files: return fails,warns,{}
    means=[];deltas=[];clip_max=crush_max=0.0;sharp_min=float('inf');prev=None;bad=[]
    expected_size=(project['width'],project['height'])
    for idx,path in enumerate(files):
        try:
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                original_size=im.size
                im=im.convert('RGB'); im.thumbnail((512,512),Image.Resampling.BILINEAR); arr=np.asarray(im,dtype=np.float32)/255.0
        except (OSError,UnidentifiedImageError) as exc:
            bad.append(f'{path.name}: unreadable image ({exc})');continue
        if original_size!=expected_size:
            fails.append(f'{path.name}: dimensions {original_size} != {expected_size}');continue
        y=luma(arr);mean=float(y.mean());means.append(mean)
        clip_max=max(clip_max,float((y>.99).mean()*100));crush_max=max(crush_max,float((y<.01).mean()*100))
        sharp_min=min(sharp_min,laplacian_variance(y))
        if prev is not None: deltas.append(float(np.abs(y-prev).mean()))
        prev=y
        if mean<.002 and idx>0: warns.append(f'{path.name}: near-black frame (mean={mean:.4f}); inspect visually')
    fails.extend(bad)
    if clip_max>2: warns.append(f'highlight clipping reaches {clip_max:.2f}%')
    if crush_max>25: warns.append(f'near-black pixels reach {crush_max:.2f}%')
    if sharp_min<float('inf') and sharp_min<1e-6: warns.append('one or more frames have extremely low Laplacian variance; inspect for blank/soft frames')
    if deltas:
        med=float(np.median(deltas));p99=float(np.percentile(deltas,99))
        if p99>max(.25,med*8): warns.append(f'large frame-difference outlier (p99={p99:.4f}, median={med:.4f}); inspect cuts and motion')
    stats={'frames_found':len(files),'frames_read':len(means),'expected_frames':expected,'mean_luma_range':[round(min(means),4),round(max(means),4)] if means else [],'max_clip_pct':round(clip_max,3),'max_crush_pct':round(crush_max,3),'min_laplacian_variance':round(sharp_min,8) if sharp_min<float('inf') else None,'median_frame_delta':round(float(np.median(deltas)),5) if deltas else None,'p99_frame_delta':round(float(np.percentile(deltas,99)),5) if deltas else None}
    return fails,warns,stats

def check_audio(path,project):
    fails,warns=[],[]
    with wave.open(str(path),'rb') as w:
        ch,sw,sr,nf=w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes();raw=w.readframes(nf)
    if ch not in (1,2): warns.append(f'audio has {ch} channels; this checker only analyses mono/stereo')
    if sw!=2: warns.append(f'audio is {sw*8}-bit; PCM16 analysis skipped');return fails,warns,{'duration_s':round(nf/sr,4),'channels':ch,'sample_rate':sr,'sample_width_bits':sw*8}
    x=np.frombuffer(raw,dtype='<i2').astype(np.float32)/32768.0
    if ch>1:x=x.reshape(-1,ch)
    duration=nf/sr
    if abs(duration-project['duration'])>.15:fails.append(f'audio duration {duration:.3f}s differs from project {project["duration"]:.3f}s')
    peak=float(np.max(np.abs(x))) if x.size else 0
    peak_db=20*math.log10(max(peak,1e-9));rms=float(np.sqrt(np.mean(x*x))) if x.size else 0;rms_db=20*math.log10(max(rms,1e-9))
    if peak_db>=-1.0:fails.append(f'sample peak {peak_db:.2f} dBFS is not below -1 dBFS')
    dc=np.mean(x,axis=0) if x.size else np.zeros(ch)
    corr=None
    if ch==2 and len(x):
        a,b=x[:,0],x[:,1];den=float(np.linalg.norm(a)*np.linalg.norm(b));corr=float(np.dot(a,b)/den) if den>1e-9 else 1.0
        if corr<0:warns.append(f'negative stereo correlation ({corr:.3f}); listen to mono fold-down')
    return fails,warns,{'duration_s':round(duration,4),'channels':ch,'sample_rate':sr,'sample_width_bits':sw*8,'sample_peak_dbfs':round(peak_db,2),'rms_dbfs':round(rms_db,2),'dc_offset':np.asarray(dc).round(6).tolist(),'stereo_correlation':round(corr,4) if corr is not None else None}

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('manifest',type=Path);ap.add_argument('frames',type=Path);ap.add_argument('audio',nargs='?',type=Path);ap.add_argument('--report',type=Path);a=ap.parse_args()
    project=json.loads(a.manifest.read_text(encoding='utf-8'));fails=[f'manifest: {x}' for x in check_manifest(project)];warns=[]
    ff,fw,fs=check_frames(a.frames,project);fails+=ff;warns+=fw;astats={}
    if a.audio:
        if not a.audio.exists():fails.append(f'audio file missing: {a.audio}')
        else:
            try:af,aw,astats=check_audio(a.audio,project);fails+=af;warns+=aw
            except (wave.Error,OSError) as exc:fails.append(f'audio read error: {exc}')
    result={'status':'FAIL' if fails else ('WARN' if warns else 'PASS'),'title':project.get('title'),'frames':fs,'audio':astats,'failures':fails,'warnings':warns,'limitations':['Image metrics are screening heuristics, not aesthetic evaluation.','Flash/flicker checks are not a photosensitive-safety certification.','Audio sample peak is not a standards-compliant true-peak measurement.']}
    payload=json.dumps(result,indent=2);print(payload)
    if a.report:a.report.parent.mkdir(parents=True,exist_ok=True);a.report.write_text(payload+'\n',encoding='utf-8')
    return 1 if fails else 0
if __name__=='__main__':raise SystemExit(main())
