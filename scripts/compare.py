"""Put a render beside a reference photo and report value and colour gaps.
Usage: python compare.py reference.jpg render.png [sheet.png]     (needs numpy and Pillow)
The numbers guide the eye; they are not a realism score.
"""
import sys
import numpy as np
from PIL import Image

ref, ren = (Image.open(p).convert("RGB") for p in sys.argv[1:3])
height = 720
ref, ren = (im.resize((round(im.width * height / im.height), height)) for im in (ref, ren))
sheet = Image.new("RGB", (ref.width + ren.width, height * 2))
for row, mode in enumerate(("RGB", "L")):
    sheet.paste(ref.convert(mode).convert("RGB"), (0, row * height))
    sheet.paste(ren.convert(mode).convert("RGB"), (ref.width, row * height))
sheet.save(sys.argv[3] if len(sys.argv) > 3 else "compare.png")

a, b = (np.asarray(im, dtype=np.float32) / 255 for im in (ref, ren))
for name, pct in (("shadows", 5), ("midtones", 50), ("highlights", 95)):
    va, vb = np.percentile(a.mean(axis=2), pct), np.percentile(b.mean(axis=2), pct)
    print(f"{name:10s} reference {va:.2f}  render {vb:.2f}  gap {vb - va:+.2f}")
for i, channel in enumerate("RGB"):
    print(f"mean {channel}     gap {b[..., i].mean() - a[..., i].mean():+.3f}")
