"""Numeric sanity checks for rendered frames. They catch faults; they do not judge beauty.
Usage: python qa_frames.py frame.png [more frames in order]     (needs numpy and Pillow)
"""
import sys
import numpy as np
from PIL import Image

def load(path):
    img = np.asarray(Image.open(path).convert("RGB"), dtype=np.float32) / 255
    return img @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)

def sharpness(y, n=6):
    lap = (-4 * y[1:-1, 1:-1] + y[:-2, 1:-1] + y[2:, 1:-1] + y[1:-1, :-2] + y[1:-1, 2:])
    return np.array([[t.var() for t in np.array_split(row, n, axis=1)] for row in np.array_split(lap, n, axis=0)])

previous = None
for path in sys.argv[1:]:
    y = load(path)
    s = sharpness(y)
    clipped, crushed = (y > 0.99).mean() * 100, (y < 0.01).mean() * 100
    focus = s.max() / (np.median(s) + 1e-9)
    print(f"{path}: {y.shape[1]}x{y.shape[0]} mean={y.mean():.3f} clipped={clipped:.2f}% crushed={crushed:.2f}% focus_ratio={focus:.1f}")
    if clipped > 2: print("  WARN highlights clipping")
    if crushed > 20: print("  WARN large pure-black area")
    if s.max() < 1e-4: print("  WARN nothing is sharp")
    if previous is not None and previous.shape == y.shape:
        print(f"  change from previous frame: {np.abs(y - previous).mean():.4f} (spikes suggest flicker or pops)")
    previous = y
