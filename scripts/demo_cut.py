#!/usr/bin/env python3
"""Cut a two-host exchange from reusable picture loops and separate voice clips.

Usage: demo_cut.py <work_dir> <out.mp4>
work_dir holds june-talk.mp4, june-listen.mp4, kit-talk.mp4, kit-listen.mp4,
studio.png and the four voice source clips named in SEGMENTS.
"""
import subprocess, sys, os, tempfile

W, H, FPS = 1280, 720, 30
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
CREAM, TEAL = "0xF3EAD3", "0x12343B"
GAP = 0.3

# voice source, in, out, then picture pieces as (loop, start, length); the last
# piece is stretched to cover the rest of the line plus the gap.
SEGMENTS = [
    ("june-vivix.mp4", 0.36, 14.64, [("june-talk", 0, 6), ("kit-listen", 0, 3), ("june-talk", 6, None)], "June Hartwell", None),
    ("kit-vivix.mp4", 0.82, 14.43, [("kit-talk", 0, 5.5), ("june-listen", 0, 3), ("kit-talk", 5.5, None)], "Kit Navarro", None),
    ("june-line2.mp4", 0.69, 14.86, [("june-talk", 2, 6), ("kit-listen", 3, 3), ("june-talk", 0, None)], None, None),
    ("kit-line2.mp4", 0.24, 14.84, [("kit-talk", 1, 6), ("june-listen", 3, 3), ("kit-talk", 4, None)], None,
     ["Reach      direct", "When       adulthood", "Direction  unknown", "Confidence low"]),
]

def run(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)

def main(work, out):
    tmp = tempfile.mkdtemp()
    base = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p"
    parts, n = [], 0

    def still(seconds, text=None, fade_out=False):
        nonlocal n
        vf = f"scale={int(W*1.15)}:-2,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(seconds*FPS)}:s={W}x{H}:fps={FPS},format=yuv420p"
        if text:
            vf += (f",drawbox=x=0:y=ih/2-70:w=iw:h=140:color={TEAL}@0.72:t=fill"
                   f",drawtext=fontfile={SERIF}:text='{text}':fontsize=84:fontcolor={CREAM}:x=(w-text_w)/2:y=(h-text_h)/2")
        vf += ",fade=t=in:st=0:d=0.5" if text else ""
        if fade_out:
            vf += f",fade=t=out:st={seconds-0.8}:d=0.8"
        p = f"{tmp}/p{n:02d}.mp4"; n += 1
        run("-loop", "1", "-i", f"{work}/studio.png", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", str(seconds), "-vf", vf, "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", p)
        parts.append(p)

    still(2.5, "The Sullivan Test")
    for src, a, b, pieces, name, card in SEGMENTS:
        total = b - a + GAP
        wav = f"{tmp}/a{n}.wav"
        run("-ss", str(a), "-t", str(b - a), "-i", f"{work}/{src}", "-vn",
            "-af", f"loudnorm=I=-16:TP=-1.5:LRA=11,afade=t=in:d=0.03,afade=t=out:st={b-a-0.05}:d=0.05,apad=pad_dur={GAP}",
            "-ar", "48000", "-ac", "2", wav)
        used, vids = 0.0, []
        for i, (loop, st, ln) in enumerate(pieces):
            ln = total - used if ln is None else ln
            vf = base
            if name and i == 0:
                vf += (f",drawbox=x=60:y=ih-130:w=360:h=62:color={TEAL}@0.8:t=fill:enable='between(t,0.4,3.6)'"
                       f",drawtext=fontfile={SERIF}:text='{name}':fontsize=40:fontcolor={CREAM}:x=80:y=h-122:enable='between(t,0.4,3.6)'")
            if card and i == len(pieces) - 1:
                t0 = ln - 5.6
                en = f"enable='gte(t,{t0:.2f})'"
                vf += f",drawbox=x=60:y=ih-300:w=470:h=240:color={TEAL}@0.85:t=fill:{en}"
                vf += f",drawtext=fontfile={SERIF}:text='The Sullivan Test':fontsize=38:fontcolor={CREAM}:x=84:y=h-286:{en}"
                for k, line in enumerate(card):
                    key, val = line.split(None, 1)
                    y = f"h-226+{k*42}"
                    vf += f",drawtext=fontfile={SANS}:text='{key}':fontsize=24:fontcolor={CREAM}@0.7:x=84:y={y}:{en}"
                    vf += f",drawtext=fontfile={SANS}:text='{val}':fontsize=24:fontcolor={CREAM}:x=260:y={y}:{en}"
            v = f"{tmp}/v{n}_{i}.mp4"
            run("-stream_loop", "-1", "-ss", str(st), "-i", f"{work}/{loop}.mp4", "-t", f"{ln:.3f}", "-an",
                "-vf", vf, "-c:v", "libx264", "-crf", "18", v)
            vids.append(v); used += ln
        lst = f"{tmp}/l{n}.txt"
        open(lst, "w").write("".join(f"file '{v}'\n" for v in vids))
        p = f"{tmp}/p{n:02d}.mp4"; n += 1
        run("-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", p)
        parts.append(p)
    still(1.6, fade_out=True)

    lst = f"{tmp}/all.txt"
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    run("-f", "concat", "-safe", "0", "-i", lst, "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
