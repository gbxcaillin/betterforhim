#!/usr/bin/env python3
"""Flag host clips whose picture leaves the approved shot.

Usage: picture_check.py <reference_still> <clip.mp4> [<clip.mp4> ...]

Samples two frames a second, shrinks them to 64x36 grey with a blur, and
measures the mean absolute difference from the still. A talking host in a
locked shot stays low; a cut, a reframe or a ghosted double jumps high.
Exit code 1 if any clip fails.
"""
import subprocess, sys
import numpy as np

W, H = 64, 36
LIMIT = 14.0   # worst-frame difference, 0 to 255 scale
JUMP = 12.0    # biggest change between neighbouring samples

def frames(path, still=False):
    vf = f"gblur=sigma=6,scale={W}:{H},format=gray"
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    cmd += ["-frames:v", "1"] if still else ["-r", "2"]
    cmd += ["-vf", vf if still else "fps=2," + vf, "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(float)

def check(ref, clip):
    f = frames(clip)
    d = np.abs(f - ref).mean(axis=(1, 2))
    j = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2)).max() if len(f) > 1 else 0.0
    return d.max(), d.mean(), j

def main():
    ref = frames(sys.argv[1], still=True)[0]
    bad = 0
    for clip in sys.argv[2:]:
        worst, mean, jump = check(ref, clip)
        ok = worst <= LIMIT and jump <= JUMP
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  worst {worst:5.1f}  mean {mean:5.1f}  jump {jump:5.1f}  {clip}")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
