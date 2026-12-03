#!/usr/bin/env python3
"""Check a generated host clip: picture, words and voice.

Usage:
  check_clip.py --host june|kit --line "the scripted words" [--numbers "5 2031"] [--audio-only] clip.mp4

Reads hosts.json beside this script for each host's reference still and
reference pitch. Prints one PASS or FAIL line per test and exits 1 if the clip
should be re-rolled. --numbers lists the figures the line must contain, in
order, as digits, because spoken numbers are where the model slips.
--audio-only skips the picture test, for voice-over lines
whose picture is thrown away.

Needs ffmpeg, numpy and faster-whisper.
"""
import argparse, difflib, json, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NUM = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
          "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand and".split())

def words(text, keep_numbers=False):
    out = re.findall(r"[a-z']+|\d+", text.lower().replace("’", "'"))
    return [w for w in out if keep_numbers or not (w.isdigit() or w in NUM)]

def audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def pitch(a, sr=16000):
    a = a / max(1e-6, np.abs(a).max())
    n, out = int(sr * 0.04), []
    for i in range(0, len(a) - n, n // 2):
        x = a[i:i + n]
        if np.sqrt((x ** 2).mean()) < 0.03:
            continue
        x = x - x.mean()
        c = np.correlate(x, x, "full")[n - 1:]
        lo, hi = sr // 350, sr // 60
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.4 * c[0]:
            out.append(sr / k)
    return float(np.median(out)) if out else 0.0

def frames(path, still=False, w=64, h=36):
    vf = f"gblur=sigma=6,scale={w}:{h},format=gray"
    cmd = ["ffmpeg", "-v", "error", "-i", path]
    cmd += ["-frames:v", "1", "-vf", vf] if still else ["-vf", "fps=4," + vf]
    raw = subprocess.run(cmd + ["-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", required=True)
    ap.add_argument("--line", required=True)
    ap.add_argument("--numbers", default="")
    ap.add_argument("--audio-only", action="store_true")
    ap.add_argument("clip")
    a = ap.parse_args()
    host = json.load(open(os.path.join(HERE, "hosts.json")))[a.host]
    fails = 0

    def report(name, ok, detail):
        nonlocal fails
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name:8s} {detail}")

    pcm = audio(a.clip)
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel("base.en", device="cpu", compute_type="int8").transcribe(pcm)
    heard = " ".join(s.text.strip() for s in segs)
    want, got = words(a.line), words(heard)
    ratio = difflib.SequenceMatcher(None, want, got).ratio()
    extra = len(words(heard, True)) - len(words(a.line, True))
    report("words", ratio >= 0.93 and extra <= 4, f"match {ratio:.2f}, {extra:+d} words against the script | {heard}")

    if a.numbers:
        said = re.findall(r"\d+", heard.replace(",", ""))
        report("numbers", said == a.numbers.split(), f"heard {' '.join(said) or 'none'}, wanted {a.numbers}")

    f0 = pitch(pcm)
    off = abs(f0 - host["pitch_hz"]) / host["pitch_hz"]
    report("voice", off <= 0.07, f"{f0:.0f} Hz against {host['pitch_hz']} Hz reference ({off*100:.0f}% off)")

    if not a.audio_only:
        ref = frames(os.path.join(HERE, "..", host["still"]), still=True)[0]
        f = frames(a.clip)
        d = np.abs(f - ref).mean(axis=(1, 2))
        jump = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2)).max() if len(f) > 1 else 0.0
        report("picture", d.max() <= 14 and jump <= 8, f"worst {d.max():.1f} (limit 14), biggest jump {jump:.1f} (limit 8)")

    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
