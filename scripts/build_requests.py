#!/usr/bin/env python3
"""Turn a script and its direction file into OpenArt requests.

Usage: build_requests.py <episode dir> <out dir> [line ids...]

Reads script-v2.md (one table row per clip) and direction.json:
  say:      spoken wording for lines with figures (digits become words)
  feel:     the attitude for a line, overriding the host's default
  picture:  the story still a voice-over line plays over
  pictures: prompts for the story stills
Writes video-requests.json (name, host, shot, line, request) and
picture-requests.json. With line ids, only those lines are written (re-rolls).
"""
import json, math, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = "https://cdn.openart.ai/"
REF = {
    "JUNE": ("doll", "openart-ai/production/2026-12/create-image/nN90WiPr5Ngn0IWrVHQd/image_1796329551168_f7ca2ea3_1796329551337_31efc717.png",
             "openart-uploads/production/2026-12/create-video/nN90WiPr5Ngn0IWrVHQd/june-voice-ref_1796298179759_1484a443.mp3"),
    "KIT": ("teddy", "openart-ai/production/2026-12/create-image/nN90WiPr5Ngn0IWrVHQd/image_1796337376147_8cb4566e_1796337376226_2d4e047d.png",
            "openart-uploads/production/2026-12/create-video/nN90WiPr5Ngn0IWrVHQd/kit-voice-ref_1796298181462_dd1924c9.mp3"),
    "TOCK": ("tock", "openart-ai/production/2026-12/create-image/nN90WiPr5Ngn0IWrVHQd/image_1796331808428_4432340d_1796331808489_055c5361.png",
             "openart-uploads/production/2026-12/create-video/nN90WiPr5Ngn0IWrVHQd/tock-voice-ref_1796331578529_2a7f47f3.mp3"),
    "PIP": ("pip", "openart-ai/production/2026-12/create-image/nN90WiPr5Ngn0IWrVHQd/image_1796331805313_49999023_1796331805411_85a2f835.png",
            "openart-uploads/production/2026-12/create-video/nN90WiPr5Ngn0IWrVHQd/pip-voice-ref_1796331580778_a15049c9.mp3"),
}
SHOT = {
    "JUNE": ("Animate Image 1 exactly as painted: the same hand-painted gouache cloth grandmother doll at the same tiny desk, the same "
             "framing, thimble microphone, lamp, papers and nursery wall, a locked-off camera and one continuous take with no cuts, "
             "dissolves or added objects. She comes gently to life like a soft puppet: her small embroidered mouth opens and closes "
             "clearly with each word, lips in sync with the words, she smiles, her head tilts and her bead eyes blink now and then. "
             "She speaks in the voice of Audio 1, but {feel}. Her delivery is conversational and flowing, at a natural lively pace "
             "with no long pauses. She says exactly these words once, with nothing added before, between or after them, then closes "
             "her mouth and stays silent: \"{line}\" Audio: her voice only, close and clear, in a quiet room. No music."),
    "KIT": ("A single static shot that never changes. Animate Image 1 exactly as painted: the first frame is Image 1 itself and "
            "every later frame keeps the identical composition and the same warm evening light, a flat hand-painted gouache "
            "illustration with visible brushwork, never a three-dimensional render. The teddy bear in his teal scarf stays in the "
            "green armchair on the right of the frame, with the standing lamp, the toy chest, the small cotton reel and the notebook "
            "on the left and plain yellow wallpaper behind. The camera is locked off for the whole clip: no cuts, no zoom, no change "
            "of angle, no mirroring, no dissolves. Nothing is added: no window, no curtains, no shelves, no cups, no second "
            "microphone, no microphone on an arm or stand. Only the bear moves: his small stitched mouth opens and closes clearly "
            "with each word, lips in sync with the words, his head tilts and his button eyes blink. He talks in the exact voice of "
            "Audio 1, {feel}. No long pauses. He says exactly these words once, with nothing added before, between or after them, "
            "then closes his mouth and stays silent: \"{line}\" Audio: his voice only, close and clear, in a quiet room. No music."),
    "TOCK": ("Animate Image 1 exactly as painted. The first frame is Image 1 itself and the picture stays a flat hand-painted gouache "
             "illustration with visible brushwork throughout, never a three-dimensional render: the same wind-up tin toy robot "
             "standing on the same wooden bookshelf, the same framing, the same row of books on the left, the same wooden blocks and "
             "abacus on the right, the same cotton reel microphone and ochre wall, a locked-off camera and one continuous take with "
             "no cuts, no change of angle, no dissolves and no added objects. Only the robot moves: his hinged rectangular jaw opens "
             "and closes clearly with each word, in sync with the words, his square head tilts slightly and the key at his side turns "
             "slowly. He speaks in the exact voice of Audio 1, {feel}. He says exactly these words once, with nothing added before, "
             "between or after them, then closes his jaw and stays silent: \"{line}\" Audio: his voice only, close and clear, in a "
             "quiet room. No music."),
}
FEEL = {
    "JUNE": "warm, motherly and nurturing, smiling as she talks, like a loving grandmother telling the family what happened this week",
    "KIT": "warm, curious and quick, thinking out loud for a friend",
    "TOCK": "light, even and precise, deadpan but friendly",
}
PACE = {"JUNE": 2.4, "KIT": 2.6, "TOCK": 2.5, "PIP": 2.6}
STYLE = ("A stylised editorial illustration, clearly a hand-painted gouache painting with visible brushwork, simplified shapes and a "
         "soft paper texture, in a warm muted palette of ochre, deep teal and cream. The painting fills the whole frame edge to edge "
         "with no border, no frame and no blank paper margin. {scene} No people with visible faces. Every surface is free of lettering "
         "and numbers.")


def rows(ep):
    for m in re.finditer(r"^\| (\w+) \| (JUNE|KIT|TOCK|PIP) \| (cam|vo) \| (.+?) \|$", open(f"{ep}/script-v2.md").read(), re.M):
        yield m.groups()


def main(ep, out, only):
    d = json.load(open(f"{ep}/direction.json"))
    os.makedirs(out, exist_ok=True)
    ids = json.load(open(f"{ROOT}/scripts/hosts.json"))
    vids = []
    for lid, host, shot, text in rows(ep):
        if only and lid not in only or not only and lid in d.get("recorded", []):
            continue
        say = d["say"].get(lid, text)
        assert not re.search(r"\d", say), f"{lid}: digits left in the spoken line"
        dur = max(5, math.ceil(len(say.split()) / PACE[host] + 0.5))
        assert dur <= 15, f"{lid}: {dur} s is over the 15 s limit"
        key, img, voice = REF[host]
        vids.append({"name": lid, "host": key, "shot": shot, "line": text, "request": {
            "model": "vivix-w1", "mode": "element2video", "params": {
                "prompt": SHOT[host].format(feel=d["feel"].get(lid, FEEL[host]), line=say),
                "duration": dur, "resolution": "720p", "aspectRatio": "16:9", "enhancePrompt": False,
                "visualReferences": [
                    {"type": "image", "id": ids[key]["openart"]["image"], "url": CDN + img, "label": "Image 1"},
                    {"type": "audio", "id": ids[key]["openart"]["voice"], "url": CDN + voice, "label": "Audio 1", "audioRole": "voice_reference"}]}}})
    json.dump(vids, open(f"{out}/video-requests.json", "w"), indent=1)
    pics = [{"name": k, "request": {"model": "nano-banana-pro", "mode": "text2image", "params": {
        "prompt": STYLE.format(scene=v), "imageCount": 1, "aspectRatio": "16:9", "resolution": "1K"}}}
        for k, v in d["pictures"].items()]
    if not only:
        json.dump(pics, open(f"{out}/picture-requests.json", "w"), indent=1)
    secs = sum(v["request"]["params"]["duration"] for v in vids)
    print(f"{len(vids)} clips, {secs} s, about {secs * 6} credits; {0 if only else len(pics)} pictures, {0 if only else len(pics) * 40} credits")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], set(sys.argv[3:]))
