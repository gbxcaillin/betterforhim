#!/usr/bin/env python3
"""Run check_clip.py over every clip named in a video-requests.json.

Usage: check_all.py <work dir> [line ids...]
Prints one line per clip and, last, the ids that failed (for build_requests.py).
"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main(work, only):
    bad = []
    for v in json.load(open(f"{work}/video-requests.json")):
        if only and v["name"] not in only:
            continue
        clip = f"{work}/clips/{v['name']}.mp4"
        if not os.path.exists(clip):
            print(f"{v['name']:4} MISSING"); bad.append(v["name"]); continue
        cmd = ["python3", f"{HERE}/check_clip.py", "--host", v["host"], "--line", v["line"], clip]
        if v["shot"] == "vo":
            cmd.insert(-1, "--audio-only")
        out = subprocess.run(cmd, capture_output=True, text=True).stdout
        fails = [l for l in out.splitlines() if l.startswith("FAIL")]
        print(f"{v['name']:4} {v['shot']:3} {'ok' if not fails else ' / '.join(fails)}")
        if fails:
            bad.append(v["name"])
    print("FAILED:", " ".join(bad))


if __name__ == "__main__":
    main(sys.argv[1], set(sys.argv[2:]))
