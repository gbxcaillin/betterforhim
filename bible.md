# The Sullivan Test: show bible

Status: characters, look, name and cadence approved 3 December 2026. Voices and visual kit not yet made.

## Direction change (4 December 2026)

This section overrides anything below that disagrees with it. It comes from two rounds of feedback on the first full cut of episode 001, from Sully's dad and then his mum.

**What the show is now.** Fun facts, good news and cool history, told by a group of Sully's friends who have his interests at heart. It is no longer a news review. Hard news (disease outbreaks, house prices, wars, elections) is out unless it is plainly good news.

**The Sully link replaces the four-question verdict.** Each item still ends by turning to him, but loosely: how did this touch Sully now, how might it touch him later, or how did it shape something about him or for him. One or two spoken sentences, not a form. Reach, When, Direction and Confidence are retired as spoken labels. If a card is used, it is a plain line such as "Why it matters to Sully" with the answer under it, and every on-screen card must make sense to someone who has never seen the show.

**Friends, not presenters** (dad's feedback: "still sounds very AI generated and not conversational enough, tone and pace are off and need to be sped up"; "a group of Sully's friends doing a podcast for him, not as professionals"):

1. They talk to Sully, not about him.
2. Nobody speaks for more than about eight seconds. Remarks are mostly 5 to 15 words, with cut-ins, reactions and jokes.
3. All four toys are in the room for the whole episode.
4. Filler is welcome: "hang on", "wait, really?", a laugh, someone corrected by a friend. A shorter episode is fine.
5. One figure spoken per item at most; anything else goes on screen.
6. Kit is loose, not rigid, even when he is working something out. He moves.
7. Each item needs enough context, spoken or on a card, that it makes sense on its own.

**Segments that carry over:** On the calendar (Pip), this week in history (June), How it works (Tock asks), Good news, and Kit's note to Sully. The two main news stories and the quick round are dropped.

**Making it.** Short remarks are recorded several to a clip, one speaker per clip, and cut apart by their words (`scripts/chat_requests.py`, `scripts/chat_cut.py`), because Vivix pads a short line with gibberish. The cut speeds speech up about 6 percent, overlaps cut-ins and lays quiet room tone underneath.

## Premise

Every story is put to the same question: does this touch Sullivan's life, when, and how sure are we? The hosts assess consequences for one child. They never say who is right. Much of the news will honestly score "doesn't touch him", and the show says so.

Sullivan was born in June 2026. The three reference points used on air:

| Milestone | Year |
|---|---|
| Starts school, age 5 | 2031 |
| Adult, age 18 | 2044 |
| Age 30 | 2056 |

Sullivan is referred to by first name only, and sometimes as Sully. His image, voice, surname and any identifying family detail never appear. On screen he is a motif: a growth chart on the studio wall with marks at 5, 18 and 30.

**Where he lives (set 3 December 2026):** Melbourne, Australia. The show may say so, at city level and no finer. Every verdict is scored for a child growing up in Melbourne first. He will be well travelled, so a story about a place he is going counts as reaching him: the first trip is Japan in February 2027, when he is about eight months old. Trips are kept in `travel.md`.

## Format

- Weekly, 10 to 12 minutes, about 1,500 spoken words (shortened from 20 minutes on 3 December 2026).
- Video podcast, 16:9, illustrated.
- Two hosts, both fictional. Neither is modelled on a real person. On screen they are illustrated toys (see Hosts).

## Hosts

Fact and interpretation never come from the same voice.

**On screen (approved 3 December 2026):** the hosts are toys on a nursery shelf. June is a cloth grandmother doll; Kit is a young teddy bear. They age and weather slowly as the years pass: the doll fades and is mended, the bear is loved threadbare and patched. Reference stills are in `stills/toys/`. The characters and voices below are unchanged.

### June Hartwell: "What happened"

- Retired wire-desk editor, sixties, and the grandmother of the shelf. Named for his birth month.
- Lens: past and present. What is confirmed, what is only claimed, whether it has happened before.
- Manner (changed 3 December 2026): warm, motherly and nurturing. She is still exact about facts and still attributes every claim, but she tells them the way a grandmother tells a child something true: gently, with a smile, never as a newsreader. She praises a good question and softens hard news without bending it.
- Line she returns to: "What do we actually know?"
- Flaw: she can be over-careful, and slow to say a thing matters. Kit pulls her along.
- Voice direction: woman in her sixties, low and warm, motherly, smiling as she talks, conversational and flowing with no long pauses. Accent: neutral international English, not strongly regional.

### Kit Navarro: "What it means for him"

- Long-range forecaster with an actuarial bent, thirties.
- Lens: future. Sullivan at 5, 18 and 30. Base rates, ranges, probabilities.
- Manner: warm, curious, quick, thinks out loud, comfortable saying "I don't know".
- Line he returns to: "So where is he when this lands?"
- Flaw: sees long-term significance everywhere. June pulls him back.
- Voice direction: man in his thirties, warm, curious, quick, conversational, bright but not excitable. Male. Accent: neutral international English, not strongly regional.

## Guest toys (approved 3 December 2026)

The shelf fills up as he grows. A small recurring cast joins June and Kit, each tied to one segment. A nursery gains toys over the years, so this is the same idea as the hosts ageing.

Rules:

1. Regulars, not strangers. Two or three at a time. A new regular needs a still, a locked voice and a clean lip-sync test before it goes in a script.
2. Guests never score a story. Reach, When, Direction and Confidence stay with Kit, and the facts stay with June.
3. A guest speaks for 30 to 45 seconds at most, three or four lines, always in conversation with June or Kit.
4. Guests age too, at their own rate.
5. Plain voices. Every guest speaks neutral international English like the hosts. A souvenir toy is a character, never an accent: the object carries the place.
6. The privacy rules apply to guests as they do to hosts.

### Tock: How it works

- A wind-up tin robot with one key in his back. He asks the literal question a main story left hanging, and repeats the answer back to check it.
- Manner: exact, deadpan, pleased when something adds up. Starts with "Query." and confirms with "Checking."
- Why he is here: he frees Kit from playing the fool, and June has someone to explain to.
- Ageing: the paint chips, the tin dulls and spots with rust, the key is replaced by one that does not match.
- Voice direction: a light, even, precise male voice, gently clipped, deadpan but friendly, a natural human voice with no electronic effect. Accent: neutral international English.

### Pip: On the calendar

- A small painted wooden bird with a canvas satchel of blank postcards. She carries the post, so she knows what day it is everywhere.
- Manner: bubbling over. She cannot wait to tell you, interrupts herself, and treats every fun fact as the best one yet. Opens with "On the calendar!"
- She brings the special day somewhere in the world. June keeps this week in history, and Kit keeps "if Sully had been this age then".
- Ageing: the paint wears at the beak and wing tips, the satchel frays and fills.
- Voice direction: a woman in her forties, bright, quick and delighted, almost laughing, excited to share. Accent: neutral international English.

### Souvenir toys

One toy comes home from each trip and joins the shelf in the first episode after it. It speaks only when a story is about its place, under the same rules as any guest. Over eighteen years the shelf becomes a record of where he has been. The list is in `travel.md`.

## The Sullivan Test (verdict)

Every story closes with the same four lines, spoken by Kit and shown on a card:

- **Reach:** direct, indirect or none.
- **When:** early years (0 to 5), school years (5 to 18) or adulthood.
- **Direction:** better, worse, mixed or unknown.
- **Confidence:** low, medium or high, plus the one thing that would change their minds.

## Episode template

| # | Segment | Length | Who leads |
|---|---|---|---|
| 1 | Cold open: the week in two sentences | 0:40 | June |
| 2 | Main story one: facts, projection, verdict | 2:30 | June, then Kit |
| 3 | Main story two | 2:30 | June, then Kit |
| 4 | How it works: one idea behind this week's news, explained plainly | 1:45 | Tock asks, June explains |
| 5 | On the calendar: a special day somewhere this week, and this week in history | 1:30 | Pip, then June and Kit |
| 6 | Quick round: three headlines, one line and a verdict each | 1:15 | Both |
| 7 | One good-news story, scored the same way | 1:00 | Both |
| 8 | Note to Sully: one thing from this week, addressed to him at 18 | 0:45 | Alternates |

The earlier 20 minute template (three main stories, five quick headlines, no explainer) was used for episode 001 and the four back issues.

**How it works** is the teaching part. It takes one idea a main story depends on and explains it so a curious twelve year old could follow: what an interest rate is, how a vaccine protects people who have not had it, what inflation measures, how a bill becomes a law. No news in it, no verdict, one everyday comparison, and it should still be true in ten years.

**On the calendar** is the light part, in two halves. First, a day being marked somewhere in the world this week (a national day, a festival, a children's custom): what it is, and what a child his age would be doing if he were there. Second, something that happened in this week in history, told through one question: if Sully had been this same age then, what would it have meant for him? Prefer Melbourne, Victoria and the places he is travelling to. It may be funny. It is never a list of dates.

### On camera and voice-over (approved 3 December 2026)

Hosts are on camera, lip-synced, for about 40% of the running time. The rest is their voices over story visuals, title cards and the verdict card.

| Segment | On camera | Voice over visuals |
|---|---|---|
| Cold open | June's welcome, Kit's introduction | The headline sentences |
| Main stories | June's first line, the handover to Kit, Kit's verdict | The facts and the projection |
| How it works | The question and the closing line | The explanation, over simple diagrams drawn in the edit |
| On the calendar | Kit's opening and June's last line | The day and the history, over illustrations |
| Quick round | June's intro | The headlines and their verdicts |
| Good news | The opening line and the verdict | The story |
| Note to Sullivan | All of it | None |

Voice-over audio comes from Vivix W1 with the voice reference; its picture is thrown away. Every clip's length is fitted to its line.

## Editorial rules

1. Every stated fact has two independent sources. Wire services and primary documents first.
2. Claims are attributed to whoever made them and never adopted as the show's own.
3. Where a story is contested, the strongest version of each reading is given, in comparable length and tone.
4. No adjectives of judgement in June's segments. No predictions without a stated confidence in Kit's.
5. The story mix is fixed: at least one good story and one that is not, across the main two and the good-news slot; at least two world regions; and at least one story from Australia or from a place he is about to visit.
6. "Doesn't touch him" is a valid and common verdict.
7. No financial, medical or legal advice. The show describes consequences; it does not tell anyone what to do.
8. Corrections are read at the top of the next episode.
9. Every episode folder keeps its source list beside the script.
10. Tone (set 3 December 2026). Serious stories are told as serious, without counts of people or children who died and without graphic detail. Say what is happening, how large it is in plain words ("a large outbreak", "the heaviest attack in months"), who is affected and what is being done. Counts of cases, prices, votes and money are fine.
11. A story whose only content is death or cruelty (an obituary, an atrocity, a disaster toll) is left out unless it changes something for him. At most one grave story among the main two, and never as the last thing before the Note.
12. Every episode has something to learn (How it works), something light (On the calendar) and something that went right (good news).
13. Topical, not dry. The hosts may be funny, may tease each other and may enjoy a story. The neutrality is about politics, not personality.
14. Hard topics are not avoided. If a story will shape his life (war, climate, disease, housing, technology), it runs, told plainly and under rule 10. Leaving a story out because it is uncomfortable is a failure; leaving it out because it does not touch him is the format working.

## Visual style

Stylised editorial illustration: warm, hand-painted, slightly textured, soft evening light. A small radio-style studio with two desks, a window, and the growth chart on the wall. Not photoreal, so the hosts are never mistaken for real newsreaders.

- **One-time kit:** portrait of each host, the studio set, and about a dozen reusable loops per host (talking, listening, thinking, reacting, a two-shot).
- **Weekly:** a title card per story, two or three illustrative clips per main story, the verdict card.
- No generated on-screen text. Titles, names and verdict cards are set in the edit.
- No depictions of real people. Story clips illustrate places, objects and situations.

## Production pipeline

The working procedure is in `PRODUCTION.md`. In outline:

1. Research the week and pick stories against the mix rule.
2. Script, then sign-off before anything is recorded.
3. Voices in ElevenLabs, one saved voice per host, reused every episode.
4. Story visuals in OpenArt. Credits are quoted before any batch.
5. Cut to the audio with ffmpeg. Check the frame strip, silences, loudness and pixel format before sending.
6. Deliver the file for review.

## Tooling decisions (3 December 2026)

- ElevenLabs is on the free tier: 10,000 characters a month, 7,063 left this month. One episode is about 18,000 characters, so it cannot carry the show. Voices come from OpenArt unless the plan is upgraded.
- OpenArt: project "Personal Project", folder "The Sullivan Test". Balance 95,748 credits on the day.
- Look test: Nano Banana Pro, text2image, 16:9, 1K, 40 credits an image.
- Reference prices for 30 seconds of talking host with sound: Seedance 2.5 Draft 480p element2video 1,810 credits; Wan 3.0 standard 720p element2video 1,200 credits; Vivix W1 720p is listed at 5 credits a second (about 150).

## Approved stills (3 December 2026)

All in OpenArt, Personal Project, folder "The Sullivan Test". Nano Banana Pro.

| Asset | Pick | OpenArt resource | Notes |
|---|---|---|---|
| June | A | `ItJG1UpW2VepI2DzdHpo` (original), `2oPmmK3MLGBSHORXQxpE` (2K edit) | Paper border cropped locally to 1920x1080 and uploaded as `JSah5PrmlEejl8yLjtaM` for start frames |
| Kit | B | `yRiqrzdo6oHoR8oRvh6I` (original), `67OX8YsiGCdW8yvblDoT` (2K edit, borderless, notebook repainted as plain curves) | Use the 2K edit as start frame |
| Studio | A | `B9u78Lb9qsBjVGVIcAEi` (original), `0zvixucV0EKyW8IlA4L1` (2K edit, evening relight) | Still has a paper border; crop before use |

Lesson: Nano Banana Pro paints a white paper border on "gouache painting" prompts and an edit pass does not reliably remove it. Crop locally, or say "full-bleed, the painting runs to every edge" in the first prompt.

## Voice audition (3 December 2026)

Each host speaks a 15 second cut of the approved line, image2video from the approved still, 720p, on two models: Vivix W1 (75 credits a clip) and Wan 3.0 standard (600 credits a clip). Vivix W1 tops out at 15 seconds a clip, so an episode on it is about 80 clips.

Results (checked by frame strip, loudness and transcription; voice quality still to be judged by ear):

| Clip | OpenArt resource | Words | Picture | Loudness |
|---|---|---|---|---|
| June, Vivix W1 | `8HL2tBLGRs3bb3YgyPuo` | Exact | Drifts: mic arm changes, a glass and a monitor appear, reframes near the end | -16.0 LUFS |
| Kit, Vivix W1 | `C5hmFR5FMOFrQBzEtWUQ` | Exact | Stable | -14.5 LUFS |
| June, Wan 3.0 | `R27GIjkXg38Ctxg9wp10` | Exact | Stable | -7.0 LUFS, needs turning down |
| Kit, Wan 3.0 | `6bXYy05v9JLlqiFKgOUe` | Exact | Stable | -7.0 LUFS, needs turning down |

## Voice lock (3 December 2026)

Vivix W1 chosen for both voices. Voice references are the chosen audition clips, trimmed under 15 seconds (the model rejects longer audio) and uploaded to OpenArt:

| Host | Voice reference upload | Source clip |
|---|---|---|
| June | `22RdlBBufAdbGuqAoPad` | `8HL2tBLGRs3bb3YgyPuo`, 1.8 s to 14.3 s |
| Kit | `muWq0rmNSgz23t1UXFoW` | `C5hmFR5FMOFrQBzEtWUQ`, 0.6 s to 14.2 s |

Consistency test: a new line per host, element2video with the still as Image 1 and the voice as Audio 1 (audioRole voice_reference), 15 s, 720p, 90 credits a clip. Results `4hNsgaVMH1Ixsxg3x3MB` (June) and `r21BIf4EKXOA0pCjej6l` (Kit).

- Words: exact on both.
- Voice: median pitch within 3 Hz of the reference on both (June 195 against 198, Kit 135 against 131). Still to be confirmed by ear.
- Picture: not reliable. June shows a ghost double and a stray glass for the first five seconds; Kit is reframed with a doubled mic arm. "Nothing enters or leaves the frame" in the prompt did not prevent it.

Working conclusion: Vivix W1 with a voice reference is the dialogue audio source. Its picture is discarded. Host picture comes from a one-time kit of stable loops cut to the audio.

## Option 1 demo (3 December 2026)

Silent host loops on Wan 3.0 image2video, 720p, standard, start frame and end frame both set to the approved still so each loop closes on itself. 40 credits a second.

| Loop | Length | OpenArt resource |
|---|---|---|
| June talking | 10 s | `c2uks69o75AQquS5M0DT` |
| June listening | 6 s | `ykIjDyP3Bt5SwBnZjSIo` |
| Kit talking | 10 s | `ZPUtcJlUaybhUJMPrbbU` |
| Kit listening | 6 s | `9JZh7AN2gcuKpumqtFy8` |

All four held the framing and the painted look. `scripts/demo_cut.py` cuts them to the four Vivix W1 voice clips with a title, name tags and a verdict card: 62 seconds, 1280x720, yuv420p, -16.2 LUFS.

Verdict on the demo: rejected. Loops cut to separate audio look dubbed, and more loops would not fix it because a loop cannot follow the words. The mouth has to be generated with the speech.

## Anchored lip-sync test (3 December 2026)

Vivix W1 element2video, 15 s, 720p, with three references: the still (Image 1), the stable Wan talking loop (Video 1) and the voice (Audio 1). Prompt opens "Recreate the shot in Video 1 exactly".

| Clip | OpenArt resource | Words | Voice pitch | Picture |
|---|---|---|---|---|
| June | `cDp9rxRC6albPsSDloki` | Exact | 197.5 Hz, matches the reference | Stable for the full 15 s |
| Kit | `2vHI1aZTuxR0ix1hCGeo` | Exact | 133 Hz, matches the reference | Fails: cuts between a hands close-up, a face close-up and a wide of a different room |

One clean take out of two. Vivix W1 gets the voice and words right every time so far; the picture is a coin toss and has to be checked clip by clip.

Verdict: June's anchored clip approved as well synced.

## Keep-rate sample (3 December 2026)

Twelve reusable show lines (six a host: welcome, corrections, handover, quick round, good news, sign-off, verdict lines, note to Sullivan), Vivix W1 element2video, anchored as above, all at 15 s. Then the five lines with bad words re-run with the clip length fitted to the line and the instruction "says exactly these words once, with nothing added before, between or after them, then closes her mouth and stays silent".

| Run | Clips | Words exact | Picture passes the check | Clean on both |
|---|---|---|---|---|
| First pass, all 15 s | 12 | 6 | 4 | 3 |
| Re-run, length fitted | 5 | 5 | 1 (3 hold the shot by eye) | 1 to 3 |

Lessons:

- A line shorter than the clip gets padded with gibberish or a repeated sentence. Fit `duration` to the line (June about 2.4 words a second, Kit about 2.6) and tell the model to say the words once and stop. That fixed the words in five out of five.
- Numbers are fragile for Kit. "five in twenty thirty-one, eighteen in twenty forty-four" stumbled at 15 s and was exact at 14 s with the stop instruction.
- The picture is the weak point: cuts to a close-up, a ghosted dissolve, a stray object, or a steady shot at a slightly different framing. About one clip in three or four is clean.
- `scripts/picture_check.py` catches cuts and big reframes reliably. Small artefacts, such as a faint ghost or an added mug, sit near its threshold and still need an eye.

Clean takes worth keeping: June welcome `NhHnB5wg9IHD8b8hmVha`, June handover `51ra2SuYNDnumJQptktp`, June quick round `jnQbgq3gd1a04AtD5ubN`, Kit verdict `KQjbKHIJRPPFPlKTzrvd`.

## Wan 3.0 voice test (3 December 2026)

Wan 3.0 element2video, standard, 720p, still as Image 1 and the voice as Audio 1 (voice_reference), length fitted to the line, 40 credits a second.

| Clip | OpenArt resource | Words | Picture | Median pitch | Reference pitch |
|---|---|---|---|---|---|
| June, corrections line, 13 s | `NXRKlDTebdL1OMD7nTSp` | Exact | Passes, steady | 180 Hz | 198 Hz |
| Kit, change-my-mind line, 12 s | `Toxm5j82xfJCRsRCtvNB` | Exact | Passes, steady | 150 Hz | 131 to 135 Hz |

Wan holds the picture (eight clips out of eight so far) and says the words, but it does not hold the voice: pitch is about 10% off the reference on both hosts, and it also differs from Wan's own earlier clips (June 172 Hz, Kit 136 Hz). Vivix W1 stays within 3 Hz of the reference. To be confirmed by ear.

Working conclusion: one model has to make every spoken line or each host ends up with two voices. That model is Vivix W1. On-camera shots are Vivix W1 with the picture check and re-rolls; voice-over is Vivix W1 audio only.

## Tone and pace (3 December 2026)

The first guest sample was accurate but dry. The fix, which applies to every segment:

1. Write conversation, not alternating paragraphs. Most lines are 10 to 28 words. Hosts react, interrupt, tease and thank each other by name.
2. No line is only information. Each one has an attitude: delight, sympathy, mock outrage, pride.
3. Every voice prompt names the feeling as well as the voice, and ends "no long pauses".
4. Size a clip to its line with half a second to spare, not a full second.
5. In the cut, 0.15 seconds between lines, and pauses inside voice-over lines are trimmed to a quarter of a second.
6. Handovers. Every segment ends with one character handing to the next by name, in a line of its own or at the end of a line ("Pip, what's on the calendar this week?"). There are no silent title cards: the segment title is a small banner over the new speaker's first words.

## Guest toy sample (3 December 2026)

`look-test/ep001/guests-sample.mp4`, 2 min 13 s: an excerpt of How it works with Tock, then all of On the calendar with Pip. Cut with `scripts/segment_cut.py` from `look-test/ep001/plan.json`.

- Each toy has its own corner of the same nursery, and no two share a background: June at the desk by the window, Kit in the green armchair beside the toy chest (he faces left, towards June), Tock on the bookshelf, Pip on the windowsill. Two toys painted in the same seat make a cut look like one vanishing and the other appearing. Stills are in `stills/toys/`, ids in `scripts/hosts.json`.
- Tock's and Pip's voices were made by letting Vivix W1 invent a voice from the written direction on one line, then using that clip's audio as the voice reference for every later line.
- Long guest lines invite invented cutaways. Pip's 14 second line needed three takes; the prompt that held says the shot is static, nothing enters the frame and nothing she describes is shown.
- June's pitch read 178 to 190 Hz on these lines against a 198 Hz reference. The reference figure looks high; re-measure it across the accepted clips before the next recording.

## Open items

- Confirm by ear that the Wan voices differ from the Vivix ones.
- Sign off the pilot story list, script and storyboard in `episodes/001-2026-12-03/` (mock-up written 3 December 2026; see "To check before recording" in its stories.md).

### Audition lines (approved)

These are placeholder scenarios, not real news.

June:

> Good evening. Here is what we know. On Tuesday the central bank held its rate steady. That part is confirmed. The claim that cuts are coming by spring is not. It is a forecast, from one analyst, and I would treat it as one. So, Kit. What do we actually know about where this leaves him?

Kit:

> Okay, so where is he when this lands? He's five in twenty thirty-one, just starting school. If this holds, and that's a real if, it shows up in his classroom, not his cot. I'd call it indirect, school years, probably better, and my confidence is medium. What would change my mind? One more year of data pointing the other way.
