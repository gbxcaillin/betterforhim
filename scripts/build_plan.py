#!/usr/bin/env python3
"""Write the cut plan for an episode from its script and direction file.

Usage: build_plan.py <episode dir> <work dir> > plan.json

Clips are <work dir>/clips/<line id>.mp4 and stills <work dir>/pics/<name>.png.
Segment banners (direction.json, by first line) sit over the new speaker's first words, a name tag
goes on each toy's first appearance, and verdict lines get their card.
"""
import json, re, sys

NAMES = {"JUNE": "June", "KIT": "Kit", "TOCK": "Tock", "PIP": "Pip"}


def main(ep, work):
    d = json.load(open(f"{ep}/direction.json"))
    plan, seen = [], set()
    for raw in open(f"{ep}/script-v2.md"):
        m = re.match(r"\| (\w+) \| (JUNE|KIT|TOCK|PIP) \| (cam|vo) \| ", raw)
        if not m:
            continue
        lid, host, shot = m.groups()
        step = {"clip": f"clips/{lid}.mp4", "shot": shot}
        if shot == "vo":
            step["still"] = f"pics/{d['picture'][lid]}.png"
        else:
            if lid in d.get("banner", {}):
                step["banner"] = d["banner"][lid]
            if host not in seen:
                step["name"] = NAMES[host]
                seen.add(host)
            if lid in d.get("flip", []):
                step["flip"] = True
            if lid in d.get("verdict", {}):
                step["card"] = d["verdict"][lid]
        plan.append(step)
    json.dump(plan, sys.stdout, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
