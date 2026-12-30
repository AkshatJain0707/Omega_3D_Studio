#!/usr/bin/env python3
"""Tile evenly spaced frames. Usage: contact_sheet.py video.mp4 sheet.png [count=9]"""
import subprocess, sys
src, out = sys.argv[1:3]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 9
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src]))
rows = -(-n // 3)
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-vf",f"fps={n}/{dur},scale=426:-1,tile=3x{rows}","-frames:v","1",out], check=True)
