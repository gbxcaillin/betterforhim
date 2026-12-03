# The Sullivan Test

A weekly 20 minute video podcast. Two fictional hosts take the week's news, good, bad and neutral, strip out the spin, and ask one question of every story: does this touch the life of Sullivan (born June 2026), when, and how sure are we?

Personal project. Voices are designed in ElevenLabs, picture is generated in OpenArt, and the cut is assembled with ffmpeg.

| Path | Purpose |
|---|---|
| `bible.md` | Source of truth for the show: premise, hosts, voice direction, visual style, editorial rules, episode template, production pipeline |
| `PRODUCTION.md` | How a signed-off script becomes a cut: line lengths, the generation recipe, the clip checks |
| `scripts/` | `check_clip.py` (words, numbers, voice, picture), `picture_check.py`, `demo_cut.py`, `hosts.json` (reference ids and pitch) |
| `stills/` | The approved host and studio stills the picture check compares against |
| `episodes/TEMPLATE.md` | Starting point for each episode's research sheet and script |
| `episodes/<nnn>-<date>/` | One folder per episode: sources, script, verdicts |

Generated audio, clips and renders are not committed. They live in ElevenLabs, OpenArt and the delivered file.
