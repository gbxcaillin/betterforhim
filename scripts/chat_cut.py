#!/usr/bin/env python3
"""Cut a conversation from grouped clips.

Usage: chat_cut.py <chat.txt> <work dir> <out.mp4> [--speed 1.06]

Each clip in <work dir>/clips holds several remarks by one speaker (groups.json).
The remarks are found by their words (whisper word times), cut out, levelled,
sped up a little and laid on one timeline in script order: a short gap between
remarks, a small overlap where the script marks a cut-in (+), and quiet room
tone underneath so the joins are never dead silence. The picture is the
speaker's still; this is a sound test, not a lip-synced cut.
"""
import difflib, json, os, subprocess, sys, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from check_clip import words
from chat_requests import read, REF

SR, GAP, OVERLAP = 48000, 0.13, 0.12


def pcm(path, sr, extra=()):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, *extra, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def main(chat, work, out, speed):
    from faster_whisper import WhisperModel
    model = WhisperModel("base.en", device="cpu", compute_type="int8")
    lines = read(chat)
    hosts = json.load(open(f"{HERE}/hosts.json"))
    tmp = tempfile.mkdtemp()
    takes, weak = {}, []
    for name, idx in json.load(open(f"{work}/groups.json")).items():
        clip = f"{work}/clips/{name}.mp4"
        segs, _ = model.transcribe(pcm(clip, 16000), word_timestamps=True)
        heard = [(w.word, w.start, w.end) for s in segs for w in s.words]
        got, where = [], []
        for k, (w, _, _) in enumerate(heard):
            for x in words(w):
                got.append(x); where.append(k)
        want, owner = [], []
        for i in idx:
            for x in words(lines[i]["text"]):
                want.append(x); owner.append(i)
        hit = {}
        for b in difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks():
            for j in range(b.size):
                hit.setdefault(owner[b.a + j], []).append(where[b.b + j])
        for i in idx:
            n = max(1, len(words(lines[i]["text"])))
            ks = hit.get(i, [])
            if len(ks) / n < 0.75:
                weak.append((i, name, len(ks), n))
            if not ks:
                continue
            a = max(0.0, heard[ks[0]][1] - 0.10)
            if ks[0] > 0:
                a = max(a, heard[ks[0] - 1][2] + 0.02)
            b = heard[ks[-1]][2] + 0.25
            if ks[-1] + 1 < len(heard):
                b = min(b, heard[ks[-1] + 1][1] - 0.02)
            x = pcm(clip, SR, ("-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-af",
                               f"atempo={speed},afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse"))
            rms = np.sqrt((x ** 2).mean()) or 1.0
            takes[i] = x * min(8.0, 0.09 / rms)
    for i, name, k, n in weak:
        print(f"WEAK line {i + 1} ({name}): {k}/{n} words found | {lines[i]['text']}")
    # timeline
    t, starts = 0.4, {}
    for i, l in enumerate(lines):
        if i not in takes:
            continue
        starts[i] = t
        t += len(takes[i]) / SR + (-OVERLAP if l["cut_in"] else GAP)
    total = t + 0.6
    mix = np.zeros(int(total * SR) + SR, np.float32)
    for i, s in starts.items():
        k = int(s * SR)
        mix[k:k + len(takes[i])] += takes[i]
    mix = mix[:int(total * SR)]
    rng = np.random.default_rng(1)
    tone = np.convolve(rng.standard_normal(len(mix) + 400), np.ones(400) / 400, "valid")[:len(mix)]
    mix += (tone / np.abs(tone).max() * 0.004).astype(np.float32)
    wav = f"{tmp}/mix.wav"
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
    # picture: the speaker's still for as long as they hold the floor
    order = sorted(starts)
    lst = f"{tmp}/pics.txt"
    with open(lst, "w") as f:
        for n, i in enumerate(order):
            end = starts[order[n + 1]] if n + 1 < len(order) else total
            begin = 0.0 if n == 0 else starts[i]
            still = os.path.join(HERE, "..", hosts[REF[lines[i]["host"]][0]]["still"])
            f.write(f"file '{os.path.abspath(still)}'\nduration {end - begin:.3f}\n")
        f.write(f"file '{os.path.abspath(still)}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
                    "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=30,format=yuv420p",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
    said = sum(len(lines[i]["text"].split()) for i in starts)
    print(f"{len(starts)} of {len(lines)} remarks, {total:.0f} s, {said / total * 60:.0f} words a minute")


if __name__ == "__main__":
    speed = float(sys.argv[sys.argv.index("--speed") + 1]) if "--speed" in sys.argv else 1.06
    main(sys.argv[1], sys.argv[2], sys.argv[3], speed)
