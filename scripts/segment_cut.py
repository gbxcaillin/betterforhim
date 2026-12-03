#!/usr/bin/env python3
"""Cut one or more segments from checked line clips.

Usage: segment_cut.py <plan.json> <out.mp4>

plan.json is a list of steps, run in order, with paths relative to the plan:
  {"clip": "K1-pip.mp4", "shot": "cam", "name": "Pip", "banner": "On the calendar"}
  {"clip": "K2-pip.mp4", "shot": "vo", "still": "shoe2.png"}
  {"clip": "A11.mp4", "shot": "cam", "card": ["Reach: direct", "When: now", "Direction: better", "Confidence: high"]}

cam keeps the clip's own picture; vo keeps only its voice and plays it over a
slow push-in on the still. Every clip is trimmed to its speech, levelled to
-16 LUFS and followed by a short gap. Segment banners and name tags are set here, never
generated.
"""
import json, os, re, subprocess, sys, tempfile

W, H, FPS, GAP = 1280, 720, 30, 0.15
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
CREAM, TEAL = "0xF3EAD3", "0x12343B"
ENC = ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]


def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)


def speech(path):
    """Start and end of speech, from silencedetect."""
    err = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=n=-38dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", err).group(3))
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    a = ends[0] if starts and starts[0] < 0.05 and ends else 0.0
    b = starts[-1] if starts and (len(ends) < len(starts) or ends[-1] > dur - 0.05) and starts[-1] > a else dur
    return max(0.0, a - 0.12), min(dur, b + 0.18)


def note(tmp, text):
    """Words for the screen go through a file, so commas and colons need no escaping."""
    note.n = getattr(note, "n", 0) + 1
    path = f"{tmp}/t{note.n:03d}.txt"
    open(path, "w").write(text)
    return path


def push(seconds):
    return (f"scale={int(W * 1.2)}:-2,zoompan=z='1+0.0005*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={int(seconds * FPS) + 2}:s={W}x{H}:fps={FPS},format=yuv420p")


def main(plan_path, out):
    base = os.path.dirname(os.path.abspath(plan_path))
    tmp = tempfile.mkdtemp()
    parts = []
    for n, step in enumerate(json.load(open(plan_path))):
        p = f"{tmp}/p{n:02d}.mp4"
        if "title" in step:
            s = step["seconds"]
            vf = push(s) + (f",drawbox=x=0:y=ih/2-64:w=iw:h=128:color={TEAL}@0.78:t=fill"
                            f",drawtext=fontfile={SERIF}:text='{step['title']}':fontsize=76:fontcolor={CREAM}"
                            f":x=(w-text_w)/2:y=(h-text_h)/2,fade=t=in:st=0:d=0.4")
            run("-loop", "1", "-i", f"{base}/{step['still']}", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-t", str(s), "-vf", vf, *ENC, p)
        else:
            src = f"{base}/{step['clip']}"
            a, b = speech(src)
            d = b - a
            af = (f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st={d - 0.06:.3f}:d=0.06"
                  f",apad=pad_dur={GAP}")
            if step["shot"] == "cam":
                # "flip" mirrors a take the model drew the wrong way round
                vf = (("hflip," if step.get("flip") else "") +
                      f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
                      f",tpad=stop_mode=clone:stop_duration={GAP},format=yuv420p")
                if step.get("banner"):
                    bw = 90 + 23 * len(step["banner"])
                    vf += (f",drawbox=x=0:y=56:w={bw}:h=76:color={TEAL}@0.82:t=fill:enable='between(t,0.2,3.6)'"
                           f",drawtext=fontfile={SERIF}:textfile={note(tmp, step['banner'])}:fontsize=52:fontcolor={CREAM}"
                           f":x=40:y=68:enable='between(t,0.2,3.6)'")
                if step.get("name"):
                    w = 60 + 24 * len(step["name"])
                    vf += (f",drawbox=x=60:y=ih-130:w={w}:h=62:color={TEAL}@0.8:t=fill:enable='between(t,0.4,3.4)'"
                           f",drawtext=fontfile={SERIF}:textfile={note(tmp, step['name'])}:fontsize=40:fontcolor={CREAM}"
                           f":x=80:y=h-122:enable='between(t,0.4,3.4)'")
                if step.get("card"):
                    # verdict card: the four lines, set here, as a lower third
                    lines = step["card"]
                    bw, bh = 70 + 14 * max(len(x) for x in lines), 34 + 42 * len(lines)
                    top = H - bh - 36
                    vf += f",drawbox=x=36:y={top}:w={bw}:h={bh}:color={TEAL}@0.88:t=fill:enable='gte(t,0.8)'"
                    for i, text in enumerate(lines):
                        vf += (f",drawtext=fontfile={SERIF}:textfile={note(tmp, text)}:fontsize=30:fontcolor={CREAM}"
                               f":x=60:y={top + 20 + 42 * i}:enable='gte(t,{0.8 + 0.5 * i:.1f})'")
                run("-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-vf", vf, "-af", af, *ENC, p)
            else:
                # voice only: squeeze pauses inside the line, then fit the picture to what is left
                wav = f"{tmp}/a{n:02d}.wav"
                run("-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", src, "-vn", "-af",
                    "silenceremove=stop_periods=-1:stop_duration=0.4:stop_silence=0.25:stop_threshold=-38dB"
                    f",loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,apad=pad_dur={GAP}", "-ar", "48000", "-ac", "2", wav)
                d2 = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                                          capture_output=True, text=True).stdout)
                run("-loop", "1", "-i", f"{base}/{step['still']}", "-i", wav,
                    "-map", "0:v", "-map", "1:a", "-t", f"{d2:.3f}", "-vf", push(d2), *ENC, p)
        parts.append(p)
    lst = f"{tmp}/all.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
