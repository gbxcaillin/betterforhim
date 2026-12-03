# Making an episode

How a signed-off script becomes a cut. The reasons behind each rule are in `bible.md`.

## 1. Break the script into lines

One line is one generated clip. Mark each line with the host, whether it is on camera or voice-over, and any figures it contains.

- Keep a line to 13 seconds or less: about 31 words for June (2.4 words a second), about 34 for Kit (2.6).
- Clip length is the word count divided by the host's pace, plus one second, rounded up. Never leave slack: a clip longer than its line gets padded with gibberish or a repeated sentence.
- Write figures as spoken words ("twenty thirty-one"), and list them as digits for the checker.
- Avoid words that are spelled one way and said two ways (wind, lead, read, live, tear, close, minute, bow, row). The voice model picks one and cannot be steered. Reword the line. Check foreign words and names by ear.
- Standing lines (welcome, corrections, quick-round intro, sign-off) are made once and reused. Clean takes are listed in `bible.md`.

## 2. Generate on Vivix W1

Model `vivix-w1`, mode `element2video`, 720p, 16:9, `enhancePrompt` false. Ids are in `scripts/hosts.json`.

On camera: three references, the host's still (Image 1), the host's Wan talking loop (Video 1) and the host's voice (Audio 1, `audioRole` voice_reference). 6 credits a second.

Voice-over: the same call. Only the audio is kept, so the picture does not need to pass.

Prompt, with the host's description and the line swapped in:

> Recreate the shot in Video 1 exactly: the same hand-painted gouache woman from Image 1 at the same desk, the same framing, microphone, lamp, papers and wall, a locked-off camera and one continuous take with no cuts, dissolves or added objects. Only her speech changes. She speaks calmly into the microphone, lips in sync with the words, in the exact voice of Audio 1, low, dry and unhurried. She says exactly these words once, with nothing added before, between or after them, then closes her mouth and stays silent: "LINE" Audio: her voice only, close and clear, in a quiet room. No music.

For Kit: "man", "notebook", "He talks into the microphone", "warm, curious and quick".

The plan runs eight videos at once. Submit in batches of eight.

## 3. Check every clip

    python3 scripts/check_clip.py --host june --line "the words" --numbers "5 2031" clip.mp4
    python3 scripts/check_clip.py --host kit --line "the words" --audio-only clip.mp4

| Test | Passes when | Catches |
|---|---|---|
| words | 93% match to the script and no more than four extra words | Gibberish padding, repeats, dropped phrases |
| numbers | The figures heard equal the figures listed | Wrong years and amounts |
| voice | Median pitch within 7% of the host's reference | A different voice |
| picture | Never more than 14 from the still, no jump above 8 | Cuts, reframes, ghosted dissolves |

Re-roll any clip that fails, up to three times, then shorten or reword the line. Expect about one on-camera clip in three to pass first time; voice-over lines pass far more often because the picture test is skipped.

The picture test misses small things: a faint ghost, a mug that was not there. Look at a frame strip of every on-camera clip that passes before it goes in the cut.

## 4. Cut

`scripts/demo_cut.py` shows the pattern: trim each clip to its speech, level to -16 LUFS, join with a 0.3 second gap, set titles, name tags and the verdict card in the edit. Voice-over lines play over story visuals.

## 5. Before sending

Frame strip, silence check, loudness line, `yuv420p`.
