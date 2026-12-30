#!/usr/bin/env python3
"""Create an illustrative stereo spatialisation prototype from a project manifest.
This is not a measured HRTF renderer. Requires NumPy. Usage: spatialize.py project.json out.wav
"""
import argparse,json,math,wave
from pathlib import Path
import numpy as np
SR=48000

def synth(kind,n,rng):
    if n<=0: return np.zeros(0,dtype=np.float64)
    t=np.arange(n,dtype=np.float64)/SR
    if kind=='drone': x=sum(np.sin(2*np.pi*f*t) for f in (55,82.5,110))/3
    elif kind=='chime': x=sum(np.sin(2*np.pi*f*t) for f in (660,990,1320))/3*np.exp(-2.2*t)
    elif kind in ('whoosh','foley'): x=np.convolve(rng.standard_normal(n),np.ones(12)/12,'same')*np.sin(np.pi*np.arange(n)/max(n,1))**2*1.5
    else: x=np.zeros(n)
    fade=min(int(.02*SR),n//2)
    if fade: x[:fade]*=np.linspace(0,1,fade);x[-fade:]*=np.linspace(1,0,fade)
    return x

def place(x,azimuth):
    if len(x)==0:return np.zeros((0,2),dtype=np.float64)
    lat=np.sin(np.radians(azimuth));idx=np.arange(len(x),dtype=float);soft=np.convolve(x,np.ones(16)/16,'same');out=[]
    for side in (-1,1):
        far=np.clip(-side*lat,0,1);delay=far*.00065*SR;src=x*(1-far)+soft*far
        behind=np.clip(-np.cos(np.radians(azimuth)),0,1);src=src*(1-.5*behind)+soft*.5*behind
        out.append(np.interp(idx-delay,idx,src,left=0)* (1-.45*far))
    return np.stack(out,axis=1)

def render(manifest,dest):
    p=json.loads(Path(manifest).read_text(encoding='utf-8'));duration=float(p['duration'])
    if not math.isfinite(duration) or duration<=0:raise ValueError('duration must be finite and positive')
    mix=np.zeros((int(round(duration*SR)),2),dtype=np.float64);rng=np.random.default_rng(int(p.get('seed',0)))
    for a in p.get('audio',[]):
        start=int(round(a['start']*SR));n=min(int(round((a['end']-a['start'])*SR)),len(mix)-start)
        if n<=0:continue
        az=np.linspace(float(a['azimuth'][0]),float(a['azimuth'][1]),n)
        mix[start:start+n]+=place(synth(a['sound'],n,rng),az)*float(a.get('gain',.4))
    peak=float(np.max(np.abs(mix))) if mix.size else 0.0
    if peak>.84:mix*=.84/peak
    dest=Path(dest);dest.parent.mkdir(parents=True,exist_ok=True)
    with wave.open(str(dest),'wb') as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
    db=20*math.log10(max(float(np.max(np.abs(mix))),1e-9))
    print(f'wrote {dest}: {len(mix)/SR:.2f}s, 48 kHz stereo PCM, sample peak {db:.1f} dBFS; simplified prototype, not measured HRTF')

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('manifest');ap.add_argument('output');a=ap.parse_args();render(a.manifest,a.output)
if __name__=='__main__':main()
