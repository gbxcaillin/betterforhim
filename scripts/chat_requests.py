#!/usr/bin/env python3
"""Requests for a conversation: short remarks, several to a clip, one speaker per clip.

Usage: chat_requests.py <chat.txt> <out dir>

Vivix pads a short line with gibberish, so a speaker's remarks are grouped into
clips of up to 13 seconds, said one after another with a pause between them.
chat_cut.py finds each remark in the clip by its words and cuts it out.
Writes video-requests.json and groups.json (clip name -> line numbers).
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_requests import CDN, REF

WHO = {
    "JUNE": ("the hand-painted cloth grandmother doll at her desk", "her", "She",
             "but relaxed and quick: a warm, funny grandmother chatting with old friends at the kitchen table, teasing them, "
             "talking fast and easily, never reading aloud and never presenting"),
    "KIT": ("the hand-painted teddy bear in his armchair", "his", "He",
            "but loose and quick: a laid-back young bloke chatting with his mates on the couch, thinking out loud, a bit "
            "cheeky, laughing at himself, talking fast and casually, never reading aloud and never presenting"),
    "TOCK": ("the hand-painted wind-up tin robot on the bookshelf", "his", "He",
             "light, even and precise, deadpan and dry, quick, like the literal-minded friend in the group"),
    "PIP": ("the hand-painted small wooden bird on the windowsill", "her", "She",
            "bubbling over, fast and excitable, the youngest of a group of friends who cannot help butting in"),
}
PROMPT = ("A single static shot that never changes: {desc}, exactly as painted in Image 1, a flat gouache illustration, the camera "
          "locked off, no cuts. Only the mouth moves. This is {pos} side of a fast, natural chat between close friends recording a "
          "podcast for a child they love. {pro} speaks in the voice of Audio 1, {feel}. {pro} says these {n} separate remarks one "
          "after another, each exactly once and exactly as written, with a short silent pause of about one second after each remark "
          "and nothing added before, between or after them: {lines} Then {pro_l} stays silent. Audio: {pos} voice only, close "
          "and clear, in a quiet room. No music.")
PACE, PAUSE, LIMIT = 2.9, 0.9, 13.0


def read(path):
    out = []
    for raw in open(path):
        m = re.match(r"(JUNE|KIT|TOCK|PIP): (.+?)( \+)?$", raw.strip())
        if m:
            out.append({"host": m.group(1), "text": m.group(2), "cut_in": bool(m.group(3))})
    return out


def main(chat, out):
    lines = read(chat)
    ids = json.load(open(f"{ROOT}/scripts/hosts.json"))
    groups = []
    for i, l in enumerate(lines):
        need = len(l["text"].split()) / PACE + PAUSE
        g = next((g for g in groups if g["host"] == l["host"] and g["secs"] + need <= LIMIT), None)
        if g is None:
            g = {"host": l["host"], "lines": [], "secs": 0.5}
            groups.append(g)
        g["lines"].append(i)
        g["secs"] += need
    reqs, index = [], {}
    for n, g in enumerate(groups):
        name = f"{g['host'].lower()}{n:02d}"
        key, img, voice = REF[g["host"]]
        desc, pos, pro, feel = WHO[g["host"]]
        said = " ... ".join(f"\"{lines[i]['text']}\"" for i in g["lines"])
        reqs.append({"name": name, "request": {"model": "vivix-w1", "mode": "element2video", "params": {
            "prompt": PROMPT.format(desc=desc, pos=pos, pro=pro, pro_l=pro.lower(), feel=feel, n=len(g["lines"]), lines=said),
            "duration": max(5, min(15, math.ceil(g["secs"]))), "resolution": "720p", "aspectRatio": "16:9", "enhancePrompt": False,
            "visualReferences": [
                {"type": "image", "id": ids[key]["openart"]["image"], "url": CDN + img, "label": "Image 1"},
                {"type": "audio", "id": ids[key]["openart"]["voice"], "url": CDN + voice, "label": "Audio 1",
                 "audioRole": "voice_reference"}]}}})
        index[name] = g["lines"]
    os.makedirs(out, exist_ok=True)
    json.dump(reqs, open(f"{out}/video-requests.json", "w"), indent=1)
    json.dump(index, open(f"{out}/groups.json", "w"), indent=1)
    secs = sum(r["request"]["params"]["duration"] for r in reqs)
    print(f"{len(lines)} remarks, {sum(len(l['text'].split()) for l in lines)} words, {len(reqs)} clips, {secs} s, about {secs * 6} credits")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
