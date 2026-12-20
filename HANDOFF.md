# HANDOFF — stickcomp (read this first)

Status: **v3 is built, checked, and posted publicly on YouTube** (December
2026). It has a 7 s intro, all 14 stories, and a 13 s custom ending (credits
screen). The old "Thanks for watching!" card is removed. Story 14 title and
source link are filled in.
Still open: written permission from creators.

**New batch:** `SOURCE_VIDEOS.md` is the main list of 13 new source video
links to download on the other laptop (12 unique videos; see the note there).
Read it first for the links, youtube-dl steps and the logos still needed.

## What this job is

One long-form YouTube compilation video:

- **Title:** `4 Hours of "What If" Money Stories to Fall Asleep To`
- **Content:** 14 stick-animation "what if" stories from 8 creators
- **Final length:** 4:09:07.52 (14,947.52 s), 7,525,411,702 bytes (7.0 GB)
- **Output:** 1920x1080, 30 fps, H.264 High@4.0 video + AAC stereo 48 kHz
- **Final file:** `What-If-Money-Stories-Compilation-v3.mp4`
  - Local path: `/home/okcasa55/stickcomp/out/What-If-Money-Stories-Compilation-v3.mp4`
  - v2 source (untouched): `/mnt/shared/MyFiles/Downloads/What-If-Money-Stories-Compilation-v2.mp4`
- **Repo:** `Okcasa/stickcomp` (public). Only text, scripts and fonts here.
  All media (videos, art, logos, previews, final MP4) stays off git.

## Current state

- `PUBLISH_KIT_What-If-Money-Stories.md` is updated for v3 and marked
  posted: title, description, chapters checked frame by frame against v3,
  creator credits/links, thumbnail info, upload checklist.
- `thumbnails/out/intro_preview.mp4` — 7.0 s intro (210 frames).
- `thumbnails/out/ending_preview.mp4` — 13.0 s ending (390 frames).
- `thumbnails/out/thumb_03_stick_stories_moon.jpg` — 1280x720 thumbnail.
- Full process to make the intro, the ending, test stills and examples is in
  section **"Intro and ending (outro) process"** below.
- The whole pipeline can run on one machine. It needs: `ffmpeg`, Python with
  Pillow + NumPy + OpenCV, the 8 logos, one background image, and the main
  v2 MP4. See "One-machine setup" below.

## Intro and ending (outro) process

### Rule

The look is **fixed**. Keep the text, layout, fonts, colours, timings, fades
and audio exactly as built here. **Only the background image may change.**
Intro shows logos only (no names or handles). Full names, handles and logos
are in the ending and in the description.

### Files and assets (folders)

Tracked on git:
- `thumbnails/make_screens.py` — builds the intro, ending and test stills.
- `thumbnails/make_thumb_v2.py` — builds the 1280x720 YouTube thumbnail.
- `thumbnails/fonts/Poppins-ExtraBold.ttf`, `Poppins-Medium.ttf`,
  `Poppins-SemiBold.ttf` (for title + secondary text).

NOT in git (media/images; copy them by hand):
- Background art: `thumbnails/art_v2/v2_03_stickman.jpg` (1392x752 used now).
  Any 16:9 image can replace it.
- Logos: `thumbnails/logos/` with these 8 exact names:
  `NikoIf.jpg`, `MikoIf.jpg`, `kokishinmedia.jpg`, `ifnation-f4z.jpg`,
  `HeyRealityGlitch.jpg`, `QExplainsStuff.jpg`, `whatiflab469.jpg`,
  `IFOLOGYFILMS.jpg` (160x160 JPG).

### One-machine setup

All steps run on one Linux machine. No second build laptop is needed.

```bash
# 1. Tools (ffmpeg + Python)
ffmpeg -version

# 2. Python packages (use any venv or the one already on the machine)
python3 -m venv .venv
.venv/bin/pip install pillow numpy opencv-python
# On the current machine the working Python is:
# /home/okcasa55/clipforge/manwha/tools/venv/bin/python

# 3. Put the 8 logos in thumbnails/logos/ and one background in
#    thumbnails/art_v2/ (or any path you pass with --art).
```

### Step 1 — Test first: stills and background examples

Make test stills before you render any video. They are fast (no video encode).
Each run writes two 1920x1080 JPGs: `intro_still.jpg` and `ending_still.jpg`.

```bash
PY=/home/okcasa55/clipforge/manwha/tools/venv/bin/python   # or .venv/bin/python

# Current background
$PY thumbnails/make_screens.py stills

# Try another background as an example (use a separate --out folder per test)
$PY thumbnails/make_screens.py stills \
  --art thumbnails/art_v2/bg_test1.jpg --out thumbnails/out/test_bg1
```

Optional: test the YouTube thumbnail on the same background:

```bash
$PY thumbnails/make_thumb_v2.py \
  thumbnails/art_v2/bg_test1.jpg thumbnails/out/test_bg1/thumb_test.jpg
```

Background rules for a good result:
- 16:9 landscape, at least 1920x1080 (any size works; the script crops to fit).
- Dark, calm space on the left 60% for the text (the script adds a dark shade
  and vignette there too).
- Main subject (sleeping stickman, moon window, lamp) on the right side.
- No busy details or text behind the text block.
- Same background for thumbnail, intro and ending keeps the look consistent.

Show the JPG stills to the owner. Try a few backgrounds as examples, choose
one, then go to Step 2.

### Thumbnail and text effect (font effects) — exact spec

The YouTube thumbnail (`thumbnails/make_thumb_v2.py`) uses the same background
and text effect as the big titles in the intro and ending.

Build a thumbnail on any background:

```bash
$PY thumbnails/make_thumb_v2.py thumbnails/art_v2/v2_03_stickman.jpg \
  thumbnails/out/thumb_03_stick_stories_moon.jpg
# default art and out path are the same as above if you pass no arguments
```

Thumbnail image rules:
- Size 1280x720 JPG, quality 94, optimize on.
- Background cropped to fit 1280x720.
- Dark left shade: width 740 px, strength 105, shade colour (4, 6, 20).
- Font: `Poppins-ExtraBold.ttf` (tracked in `thumbnails/fonts/`).
- Each line shrinks its font size until the ink width fits `max_w`.
- Text lines (x, y = top-left of text ink):

| Line | x, y | Start size | max_w | 3D depth (dx, dy) |
|---|---|---|---|---|
| `4 HOURS` | 54, 142 | 160 | 652 | (8, 11) |
| `OF WHAT IF` | 58, 292 | 104 | 548 | (5, 8) |
| `STICK STORIES` | 60, 397 | 78 | 496 | (4, 6) |

Font effect layers (same function `text_line` is imported by
`make_screens.py` for the intro/ending big titles):
1. **Letter fill:** vertical gradient, near-white top `(253, 252, 255)` to cool
   lavender-grey bottom `(223, 216, 233)`. No outline.
2. **3D offset block:** solid dark purple `(37, 11, 66)`. Make it by stacking
   copies of the letter mask along (dx, dy) from 1 step up to the depth value;
   keep only the part outside the letters so the white fill stays clean.
3. **Soft shadow under the 3D block:** same block shifted (2, 3), Gaussian
   blur radius 5, colour `(7, 4, 18)`, opacity 0.55.
4. Draw order: soft shadow first, then 3D block, then gradient fill on top.

Small text (subtitles, names, handles in the intro/ending): Poppins SemiBold
or Medium with a simple soft shadow — shifted (2, 3), Gaussian blur radius 4,
colour `(5, 3, 15)`, opacity 0.55; colours LAV `(222, 214, 242)` or PALE
`(190, 176, 220)`. No 3D block on small text.

### Step 2 — Build the intro and ending after choosing

```bash
# Both (intro 7.0 s + ending 13.0 s) with the chosen background
$PY thumbnails/make_screens.py all \
  --art thumbnails/art_v2/<chosen.jpg> --out thumbnails/out

# Or one at a time
$PY thumbnails/make_screens.py intro  --art thumbnails/art_v2/<chosen.jpg>
$PY thumbnails/make_screens.py ending --art thumbnails/art_v2/<chosen.jpg>
```

Default background is `thumbnails/art_v2/v2_03_stickman.jpg`. If you pass no
`--art`, or if you copy the chosen image over that path, the commands are just
`$PY thumbnails/make_screens.py stills` / `all`.

Outputs:
- `thumbnails/out/intro_preview.mp4` — 7.0 s, 210 frames, 1920x1080, 30 fps,
  H.264 + AAC stereo 48 kHz, quiet pad audio.
- `thumbnails/out/ending_preview.mp4` — 13.0 s, 390 frames, same format.
- For a test background with `--out DIR`, files go in that folder instead.

Check before joining:
```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=nb_frames,r_frame_rate,width,height -of default=nw=1 \
  thumbnails/out/intro_preview.mp4
# expect nb_frames=210, 30/1, 1920, 1080
ffprobe -v error -select_streams v:0 \
  -show_entries stream=nb_frames -of default=nw=1 \
  thumbnails/out/ending_preview.mp4
# expect nb_frames=390
```

### Exact design spec (do not change)

**Background treatment (in `make_screens.py`):**
- Crop/fit background to 1920x1080.
- Dark left shade: width 1180 px, strength 88, shade colour (4, 6, 20).
- Soft vignette: 0.28, radius factor 0.62.
- Slow zoom: intro 1.000 → 1.045 over 7 s; ending 1.050 → 1.000 over 13 s.
- Fade from/to black: intro fade in 0.8 s, fade out 1.4 s; ending fade in
  0.8 s, fade out 2.0 s.

**Text styles:**
- Big title: Poppins ExtraBold, white-to-lavender gradient fill, dark purple
  3D offset shadow (same effect as the YouTube thumbnail).
- Small lines: Poppins SemiBold / Medium, soft dark shadow.
- Colours: LAV `(222, 214, 242)`, PALE `(190, 176, 220)`,
  WARM `(255, 241, 190)`.

**Intro (7.0 s) — items** (x, y = top-left of text ink; t_in = start seconds;
slide = pixels up; alpha = opacity):
| Item | x, y | Size / max width | t_in / dur / slide |
|---|---|---|---|
| `4 HOURS` | 96, 205 | 230, max_w 985, depth (12,16) | 0.7 / 0.8 s / 28 |
| `OF WHAT IF` | 102, 432 | 150, max_w 830, depth (8,11) | 1.15 / 0.8 s / 24 |
| `STICK STORIES` | 106, 592 | 112, max_w 715, depth (6,8) | 1.55 / 0.8 s / 20 |
| `14 COZY STORIES TO FALL ASLEEP TO` | 108, 726 | 30 SemiBold, LAV, alpha .92 | 2.45 / 0.8 s / 14 |
| `STORIES BY 8 CREATORS` | 108, 792 | 21 SemiBold, PALE, alpha .82 | 2.95 / 0.7 s / 10 |
| 8 logos (row) | x = 108 + i*58, y = 826 | 44 px, radius 11, alpha .96 | 3.1 + i*0.05 / 0.7 s / 10 |

Logo order: Niko, Miko, Kokishin, IFNation, Reality Glitch, QExplainsStuff,
WHATIFLAB, IFOLOGY. Avatar = round-square, radius 13, thin lavender ring,
soft shadow. No names or handles in the intro.

**Ending (13.0 s) — items:**
| Item | x, y | Size / max width | t_in / dur / slide |
|---|---|---|---|
| `THANKS FOR` | 96, 116 | 126, max_w 840, depth (8,11) | 0.6 / 0.8 s / 26 |
| `WATCHING` | 100, 224 | 186, max_w 950, depth (11,15) | 1.0 / 0.85 s / 28 |
| `SLEEP WELL` | 104, 462 | 84, max_w 510, depth (5,7) | 1.8 / 0.8 s / 18 |
| Warm crescent moon | 626, 448 | radius 38 | 1.85 / 0.8 s / 12 |
| `STORIES BY THE ORIGINAL CREATORS` | 106, 584 | 24 SemiBold, PALE, alpha .9 | 2.55 / 0.7 s / 12 |
| Creator grid (8) | col x = 106, 560; row y = 622, 690, 758, 826 | avatar 52 px radius 13; name 27 SemiBold `(241,237,251)` at +68,-4; handle 19 Medium `(177,163,208)` at +68,+26 | 2.85 + row*0.13 + col*0.05 / 0.7 s |
| `Full creator links are in the description.` | 106, 904 | 23 Medium, PALE, alpha .88 | 4.05 / 0.7 s / 10 |
| Pill `Subscribe for more cozy stories` | 106, 948 | 25 SemiBold, dark violet pill, alpha .96 | 4.65 / 0.8 s / 14 |

Grid order (rows): Niko `@NikoIf` | Miko `@MikoIf`; Kokishin `@kokishinmedia`
| IFNation `@ifnation-f4z`; Reality Glitch `@HeyRealityGlitch` |
QExplainsStuff `@QExplainsStuff`; WHATIFLAB `@whatiflab469` | IFOLOGY
`@IFOLOGYFILMS`.

**Audio (synthesized in `make_screens.py`, no outside music file):**
- 48 kHz stereo AAC 192 kbps, peak level 0.13, soft slow pad with echo
  (delays 0.19 / 0.37 / 0.61 s), fade in 0.8 s, fade out 1.6 s.
- Intro: 2 chords, 3.5 s each — `[130.81, 196.00, 261.63, 329.63, 587.33]`,
  `[110.00, 164.81, 261.63, 392.00, 493.88]`.
- Ending: 4 chords, 3.25 s each — same first chord, then
  `[110.00, 164.81, 261.63, 392.00, 440.00]`,
  `[87.31, 174.61, 220.00, 261.63, 329.63]`,
  `[130.81, 196.00, 261.63, 329.63, 587.33]`.

### Step 3 — Join intro + stories + ending (build v3)

v3 is built from 5 segments with the v2 main video. No full re-encode: the
4-hour middle is stream-copied. Cut point is before v2's old end card
(v2 time 14927.5 s = 4:08:47.5; the old "Thanks for watching!" text fades in
around 14,928.0–14,928.8 s and the story visual ends at ~14,928.0 s).

| Order | Segment | Source range | Output range | Frames | Processing |
|---|---|---|---|---|---|
| 1 | Intro | `intro_preview.mp4` (0–7.0 s) | 0–7.0 s | 210 | as rendered |
| 2 | B_start | v2 main 0–4.5 s | 7.0–11.5 s | 135 | fade in 1.2 s (video + audio) |
| 3 | C_middle | v2 main 4.5–14920.1 s | 11.5–14927.1 s | 447,468 | stream copy (`-c copy`) |
| 4 | D_end | v2 main 14920.1–14927.5 s | 14927.1–14934.5 s | 222 | fade out 1.2 s (video + audio) |
| 5 | Ending | `ending_preview.mp4` (0–13.0 s) | 14934.5–14947.5 s | 390 | as rendered |

Total: 448,425 frames; video 14,947.500 s; file 14,947.521 s; 7.0 GB.

Segment commands (template; use a work folder such as `out/v3_work/`, then
delete the work files only after the final file is checked):

```bash
V2=/mnt/shared/MyFiles/Downloads/What-If-Money-Stories-Compilation-v2.mp4
W=out/v3_work

# B_start: main 0–4.5 s, fade in 1.2 s
ffmpeg -y -ss 0 -t 4.5 -i "$V2" \
  -vf "fade=t=in:st=0:d=1.2" -af "afade=t=in:st=0:d=1.2" \
  -c:v libx264 -preset veryfast -crf 20 -profile:v high -level 4.0 \
  -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart \
  "$W/B_start.mp4"

# C_middle: main 4.5–14920.1 s (14,915.6 s), stream copy, no re-encode
ffmpeg -y -ss 4.5 -t 14915.6 -i "$V2" -c copy \
  -movflags +faststart "$W/C_middle.mp4"

# D_end: main 14920.1–14927.5 s (7.4 s), fade out last 1.2 s
ffmpeg -y -ss 14920.1 -t 7.4 -i "$V2" \
  -vf "fade=t=out:st=6.2:d=1.2" -af "afade=t=out:st=6.2:d=1.2" \
  -c:v libx264 -preset veryfast -crf 20 -profile:v high -level 4.0 \
  -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart \
  "$W/D_end.mp4"

# Copy intro and ending next to the segments, then make the list
cp thumbnails/out/intro_preview.mp4 "$W/intro_preview.mp4"
cp thumbnails/out/ending_preview.mp4 "$W/ending_preview.mp4"
cat > "$W/list.txt" <<'EOF'
file 'intro_preview.mp4'
file 'B_start.mp4'
file 'C_middle.mp4'
file 'D_end.mp4'
file 'ending_preview.mp4'
EOF

# Join with stream copy
ffmpeg -y -f concat -safe 0 -i "$W/list.txt" -c copy -movflags +faststart \
  -metadata title='4 Hours of "What If" Money Stories to Fall Asleep To' \
  out/What-If-Money-Stories-Compilation-v3.mp4
```

Important join notes:
- All segments must match: 1920x1080, 30 fps, H.264 High@4.0, yuv420p,
  AAC stereo 48 kHz. Mismatched SPS fields break stream-copy concat.
- The AAC joins can print `Non-monotonic DTS ... changing to ...` warnings.
  Output audio is 14,947.521 s (21 ms longer than video). Playback and decode
  checks passed; this is normal for concat with AAC.
- Verify after joining:
```bash
ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames,width,height,r_frame_rate,codec_name \
  -show_entries format=duration,size -of default=nw=1 \
  out/What-If-Money-Stories-Compilation-v3.mp4
# expect 448425 frames, 1920x1080, 30/1, h264, ~14947.52 s, ~7525411702 bytes
```
- Check the two joins visually (contact sheets or short clips): intro fades
  to black, story 1 fades in; story 14 fades to black, ending fades in; no old
  "Thanks for watching!" card.
- Never delete old renders. New versions get a new name; do not overwrite v2.

### Step 4 — Update docs after any change

- Every later chapter in `PUBLISH_KIT_What-If-Money-Stories.md` is 7 s later than in v2 because of
  the 7 s intro. Story 1 stays at `0:00` so YouTube shows chapters.
- Do not add a separate "Intro" chapter: YouTube needs each chapter ≥ 10 s.
- v3 chapter times, checked frame by frame against the final file (each marks
  the start of the crossfade/fade-in into that story): 0:00, 20:51, 36:21,
  50:06, 1:09:13, 1:27:22, 1:47:59, 2:09:41, 2:26:14, 2:37:02, 3:02:45,
  3:24:50, 3:35:00, 3:53:53, 4:08:55 (Ending & Credits).
- Story 2's old time (20:52) and story 9's old time (2:26:15) were 1 s late;
  fixed to 20:51 and 2:26:14 after checking frames. The ending chapter is
  12.5 s long, over YouTube's 10 s minimum.
- Story 14: `What If You Simulated 100 YEARS of Training in 1 Day?` by Miko,
  `https://www.youtube.com/watch?v=P9yzb1hOcPo`.

---

## Build rules (from the owner)

1. **Smooth fades** — video and audio fade; no hard cuts. In v3, stories
   crossfade about 0.75 s; intro and ending use fade through black (1.2 s).
2. **Creator credit** — full credits in the ending screen and description;
   intro shows logos only.
3. **Font:** Poppins (ExtraBold for big titles, SemiBold/Medium for small text)
   in the thumbnail, intro and ending. All TTF files are tracked.
4. **Story 1 is a collaboration:** show BOTH Niko and Miko logos/handles.
5. **Build in pieces**, not all 14 inputs in one ffmpeg filter graph. Check
   each piece, then join. Memory can be tight.
6. **Never delete old renders or drafts.** New versions get a new name/folder.
7. **One render at a time.**
8. Description must credit every channel and handle, with links.
9. Before upload, ask each creator for **written permission** and keep replies.
   Credit on screen is not permission and not a guarantee against YouTube
   "reused content" / "limited ads".

## Media on the machine (not in git)

### Main videos — 14 files (already joined into v2)

| # | Story | Length | Channel | Handle | Logo file |
|---|-------|--------|---------|--------|-----------|
| 1 | What If You Became the Villain Humanity DESERVED? | 20:46 | Niko + Miko (collab) | @NikoIf, @MikoIf | `NikoIf.jpg` + `MikoIf.jpg` |
| 2 | What If Every Hit Made You Stronger? | 15:30 | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 3 | What If You Found a Settings Menu for Your Body? | 13:45 | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 4 | What If You Went Back in Time to Finally Stand Up to Your Father? | 19:08 | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 5 | What If You Were Born With a Billionaire's Brain? | 18:10 | IFNation | @ifnation-f4z | `ifnation-f4z.jpg` |
| 6 | What If You Trained Beyond Human Limits and Became a God? | 20:37 | Reality Glitch | @HeyRealityGlitch | `HeyRealityGlitch.jpg` |
| 7 | What If a God Pretends to Be a Human? | 21:43 | Reality Glitch | @HeyRealityGlitch | `HeyRealityGlitch.jpg` |
| 8 | What If You Trained with 0% Vision for 10 Years? | 16:34 | QExplainsStuff | @QExplainsStuff | `QExplainsStuff.jpg` |
| 9 | What If You Were Born With INFINITE IQ in a STRICT FAMILY? | 10:48 | WHATIFLAB | @whatiflab469 | `whatiflab469.jpg` |
| 10 | What If You Could Alter Reality? | 25:44 | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 11 | What If You Could Shapeshift? | 22:06 | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 12 | What If You Could Stop Time? | 10:10 | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 13 | gravity (earlier download) | 18:54 | Miko | @MikoIf | `MikoIf.jpg` |
| 14 | What If You Simulated 100 YEARS of Training in 1 Day? (file `time.mp4`) | 35:27 source; ~15:02 in v3 | Miko | @MikoIf | `MikoIf.jpg` |

Source video files (in `/mnt/shared/MyFiles/Downloads/` on the Linux laptop)
use the same names as before, e.g.
`YTSave.to_YouTube_Media_msNhWl-KSaI_..._001_1080p.mp4`, `gravity.mp4`,
`time.mp4`. All sources: 1920x1080, 30 fps, H.264 yuv420p.
Do **not** include the extra `100-YEARS-of-Training` download.

### Logos — 8 files

`NikoIf.jpg`, `MikoIf.jpg`, `kokishinmedia.jpg`, `ifnation-f4z.jpg`,
`HeyRealityGlitch.jpg`, `QExplainsStuff.jpg`, `whatiflab469.jpg`,
`IFOLOGYFILMS.jpg` (copied from `/mnt/shared/MyFiles/Downloads/ebay_images/`
into `thumbnails/logos/`; gitignored).

## Publish and upload

Status: **posted public on YouTube** (December 2026). The upload used
`PUBLISH_KIT_What-If-Money-Stories.md`: title, description, chapter times,
all creator credits/links, thumbnail path and the upload checklist.

- Content ID showed one claim: "Drifting Emotions" (copyright, melody or
  lyrics). It has no impact on video reach and no impact on channel. It is
  not a strike. The claim was left as is.
- Written permission from all 8 channels: still open.
- Publish kit naming rule: one file per upload, named
  `PUBLISH_KIT_<Video-Name>.md` (for example
  `PUBLISH_KIT_What-If-Money-Stories.md`). Do not use the generic
  `PUBLISH_KIT.md` name again.

## Disk notes

- Root disk had ~4.2 GiB free after the v3 build. The final file is 7.0 GiB.
- `/mnt/shared/MyFiles/Downloads` had ~7.3 GiB free (93% used). Copying v3
  there is tight. Check free space first if you want it in Downloads.

## Work state

- [x] All 14 videos and 8 logos found
- [x] v2 main compilation built (4:08:59.93, old end card present)
- [x] Thumbnail built (`thumb_03_stick_stories_moon.jpg`, 1280x720)
- [x] Intro built (7 s, logos only, smooth fades)
- [x] Ending built (13 s, creator grid, replaces old card)
- [x] v3 joined and checked (448,425 frames, 4:09:07.52, fades, audio, no old card)
- [x] `PUBLISH_KIT_What-If-Money-Stories.md` and `README.md` updated for v3
- [x] Story 14 title and source link added
- [x] Owner approved background and final file (posted)
- [ ] Written permission from all 8 channels
- [x] Uploaded public on YouTube (Content ID checked: one claim from
      "Drifting Emotions", no impact, left as is)

## Open questions / notes

- `NOTES.md` holds the early plan (old 4:29:23 length);
  `PUBLISH_KIT_What-If-Money-Stories.md` and this file are the current truth.
- Background art is the only part of the intro/ending look that may change.
