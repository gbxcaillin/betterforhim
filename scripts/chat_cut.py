#!/usr/bin/env python3
"""Cut a conversation from grouped clips.

Usage: chat_cut.py <chat.txt> <work dir> <out.mp4> [--speed 1.06]

Each clip (video or audio) in <work dir>/clips holds several remarks by one speaker (groups.json).
The remarks are found by their words (whisper word times), cut out, levelled,
squeezed (pauses inside a remark are shortened), sped up a little and laid on one timeline in script order: a short gap between
remarks, a small overlap where the script marks a cut-in (+), and quiet room
tone underneath so the joins are never dead silence. The picture is the
speaker's still; this is a sound test, not a lip-synced cut.
"""
import difflib, json, os, re, subprocess, sys, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from chat_requests import read, REF

SR, GAP, OVERLAP = 48000, 0.10, 0.12


def words(text):
    # every word counts, number words included: "Two, when?" must stay with its own remark
    return re.findall(r"[a-z0-9']+", text.lower().replace("’", "'"))


def pcm(path, sr, extra=(), cut=()):
    # cut goes before -i: as an output option -t would count time after the pauses are squeezed and run into the next remark
    raw = subprocess.run(["ffmpeg", "-v", "error", *cut, "-i", path, *extra, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def main(chat, work, out, speed):
    from faster_whisper import WhisperModel
    model = WhisperModel("small.en", device="cpu", compute_type="int8")
    lines = read(chat)
    hosts = json.load(open(f"{HERE}/hosts.json"))
    tmp = tempfile.mkdtemp()
    takes, weak = {}, []
    for name, idx in json.load(open(f"{work}/groups.json")).items():
        clip = next(p for p in (f"{work}/clips/{name}.{e}" for e in ("mp4", "mp3", "wav", "m4a")) if os.path.exists(p))
        # hear the clip with word times, line the words up with the script, and cut between remarks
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
        for blk in difflib.SequenceMatcher(None, want, got, autojunk=False).get_matching_blocks():
            for j in range(blk.size):
                hit.setdefault(owner[blk.a + j], []).append(where[blk.b + j])
        # words the matcher could not place (figures, misheard names) sit between two remarks:
        # split them at the longest pause, so each goes with the remark it was said with
        spans = [(i, min(hit[i]), max(hit[i])) for i in idx if hit.get(i)]
        edges = [0]
        for (_, _, la), (_, fb, _) in zip(spans, spans[1:]):
            edges.append(1 + max(range(la, fb), key=lambda j: heard[j + 1][1] - heard[j][2]))
        end = spans[-1][2] if spans else 0
        while end + 1 < len(heard) and heard[end + 1][1] - heard[end][2] < 0.6:
            end += 1
        edges.append(end + 1)
        bounds = {i: (edges[n], edges[n + 1] - 1) for n, (i, _, _) in enumerate(spans)}
        for i in idx:
            n = max(1, len(words(lines[i]["text"])))
            ks = hit.get(i, [])
            if len(ks) / n < 0.7:
                weak.append((i, name, f"{len(ks)}/{n} words", 1))
            if not ks:
                continue
            first, last = bounds[i]
            a = max(0.0, heard[first][1] - 0.10)
            b = heard[last][2] + 0.30
            if last + 1 < len(heard):
                b = min(b, (heard[last][2] + heard[last + 1][1]) / 2)
            x = pcm(clip, SR, cut=("-ss", f"{a:.3f}", "-t", f"{b - a:.3f}"), extra=("-af",
                               "silenceremove=stop_periods=-1:stop_duration=0.25:stop_silence=0.12:stop_threshold=-38dB,"
                               f"atempo={speed},afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse"))
            if len(x) < SR * 0.1:
                weak.append((i, name, "empty", 1)); continue
            takes[i] = x * min(8.0, 0.09 / np.sqrt((x ** 2).mean()))
    for i, name, k, n in weak:
        print(f"WEAK line {i + 1} ({name}): best match {k} | {lines[i]['text']}")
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
