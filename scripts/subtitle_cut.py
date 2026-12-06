#!/usr/bin/env python3
"""Make a subtitled preview of an episode script, with no voices.

Usage: subtitle_cut.py <script.md> <out.mp4>

Reads the same file the recording uses: "HOST: text" remarks, "## Segment"
headings and 'Card: "text"' lines. Each remark is shown as a subtitle over the
speaker's still for as long as it takes to read. The segment name sits top
left; cards appear top centre. A card at the start of a segment shows over the
first remarks; a card at the end of an item holds the picture on its own.
The sound track is silence, so the voices can be laid in later.
"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
STILL = {"JUNE": "doll", "KIT": "teddy", "TOCK": "tock", "PIP": "pip"}
NAME = {"JUNE": ("June", "7FC8F2"), "KIT": ("Kit", "B8B04A"), "TOCK": ("Tock", "D8D2C4"), "PIP": ("Pip", "6F7BF0")}  # ASS colours are BBGGRR
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,DejaVu Sans,34,&H00E8F0F4,&H00E8F0F4,&H30201C1A,&H00000000,0,0,0,0,100,100,0,0,3,10,0,2,110,110,40,1
Style: Card,DejaVu Serif,32,&H00E8F0F4,&H00E8F0F4,&H204A4A1E,&H00000000,0,1,0,0,100,100,0,0,3,14,0,8,170,170,84,1
Style: Seg,DejaVu Sans,22,&H00E8F0F4,&H00E8F0F4,&H30201C1A,&H00000000,1,0,0,0,100,100,2,0,3,8,0,7,34,34,30,1
Style: Title,DejaVu Serif,60,&H00E8F0F4,&H00E8F0F4,&H204A4A1E,&H00000000,0,1,0,0,100,100,0,0,3,22,0,5,100,100,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def stamp(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def clean(s):
    return s.replace("{", "(").replace("}", ")").replace("\\", "/")


def main(script, out):
    rows = [l.strip() for l in open(script) if l.strip()]
    title = clean(re.sub(r": script.*$", "", rows[0].lstrip("# ")))
    stop = next((i for i, l in enumerate(rows) if l.startswith(("## Sources", "## To check"))), len(rows))
    rows = rows[1:stop]
    hosts = json.load(open(f"{HERE}/hosts.json"))
    ev, pics, segs = [], [], []
    t, who = 3.0, None
    ev.append((0.0, 3.0, "Title", title))
    first = next(re.match(r"(\w+): ", l).group(1) for l in rows if re.match(r"(JUNE|KIT|TOCK|PIP): ", l))
    pics.append([first, 0.0])
    for i, l in enumerate(rows):
        nxt = rows[i + 1] if i + 1 < len(rows) else "## end"
        m = re.match(r"(JUNE|KIT|TOCK|PIP): (.+?)( \+)?$", l)
        c = re.match(r'Card: "(.+)"$', l)
        if l.startswith("## "):
            if segs:
                segs[-1][1] = t
            segs.append([t, None, clean(l[3:]).upper()])
        elif c:
            d = max(4.0, 2.5 + 0.4 * len(c.group(1).split()))
            ev.append((t, t + d, "Card", clean(c.group(1))))
            if nxt.startswith("## "):
                t += d + 0.3
        elif m:
            host, text = m.group(1), clean(m.group(2))
            d = max(1.6, len(text.split()) / 2.8 + 0.7)
            name, colour = NAME[host]
            ev.append((t, t + d, "Sub", f"{{\\b1\\c&H{colour}&}}{name}{{\\b0\\c&HE8F0F4&}}   {text}"))
            if host != pics[-1][0]:
                pics.append([host, t])
            t += d
    total = t + 1.0
    segs[-1][1] = total
    ev += [(a, b, "Seg", s) for a, b, s in segs if s != "OPEN"]
    tmp = tempfile.mkdtemp()
    with open(f"{tmp}/s.ass", "w") as f:
        f.write(HEAD)
        for a, b, style, text in sorted(ev):
            f.write(f"Dialogue: {1 if style != 'Sub' else 0},{stamp(a)},{stamp(b)},{style},,0,0,0,,{text}\n")
    with open(f"{tmp}/p.txt", "w") as f:
        for n, (host, a) in enumerate(pics):
            b = pics[n + 1][1] if n + 1 < len(pics) else total
            still = os.path.abspath(os.path.join(HERE, "..", hosts[STILL[host]]["still"]))
            f.write(f"file '{still}'\nduration {b - a:.3f}\n")
        f.write(f"file '{still}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/p.txt",
                    "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-vf", f"scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,fps=25,ass={tmp}/s.ass,format=yuv420p",
                    "-t", f"{total:.2f}", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-c:a", "aac", "-b:a", "96k",
                    "-movflags", "+faststart", out], check=True)
    print(f"{out}: {total / 60:.1f} min, {sum(1 for e in ev if e[2] == 'Sub')} remarks, {sum(1 for e in ev if e[2] == 'Card')} cards")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
