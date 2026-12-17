# HANDOFF — stickcomp (read this first)

Status: **not built yet.** Source videos and logos exist on the owner's Linux
laptop. No test render has been run on the build laptop yet.

## What this job is

One long-form YouTube compilation video:

- **Title:** `4 Hours of "What If" Money Stories to Fall Asleep To`
- **Content:** 14 stick-animation "what if" stories from 8 creators
- **Total length:** 4:29:23 (16,163 s)
- **Output:** 1920x1080, 30 fps, H.264 video + AAC audio
- **Repo:** `Okcasa/stickcomp` (public). Only text files here; all media is
  kept off git and sent separately.

## Build rules (from the owner)

1. **Crossfade between stories** — video and audio both fade, about 0.5–1 s.
   No hard cuts.
2. **Creator credit on screen for the whole story** — small corner overlay:
   logo + channel name + `@handle`. Low opacity, about 35–50%, so it does not
   block the video. Optional small YouTube icon next to the handle.
3. **Font:** Roboto (YouTube's font). Check it is installed; use a clean
   sans-serif if not.
4. **Story 1 is a collaboration:** show BOTH Niko and Miko logos/handles.
5. **Build in pieces**, not all 14 inputs in one ffmpeg filter graph. Check each
   piece, then join. Memory can be tight.
6. **Never delete old renders or drafts.** New versions get a new name/folder.
7. **One render at a time.**
8. Description must credit every channel and handle, with links.
9. Before upload, ask each creator for **written permission** and keep replies.
   Credit on screen is not permission and not a guarantee against YouTube
   "reused content" / "limited ads".

## Media to get on the build laptop (about 3.8 GB)

Media is NOT in git. Move it from the Linux laptop (LocalSend or Gofile).
Keep the exact file names: they carry the YouTube video IDs.

### Videos — 14 files

On the Linux laptop:
- Stories 1–12 are in `/mnt/shared/MyFiles/Downloads/`
- Stories 13–14 are in `/home/okcasa55/media/`

| # | Story | Length | Filename | Channel | Handle | Logo file |
|---|-------|--------|----------|---------|--------|-----------|
| 1 | What If You Became the Villain Humanity DESERVED? | 20:46 | `YTSave.to_YouTube_Media_msNhWl-KSaI_What-If-You-Became-the-Villain-Humanity-DESERVED_001_1080p.mp4` | Niko + Miko (collab) | @NikoIf, @MikoIf | `NikoIf.jpg` + `MikoIf.jpg` |
| 2 | What If Every Hit Made You Stronger? | 15:30 | `YTSave.to_YouTube_Media_fHFv_kyHnxo_What-If-Every-Hit-Made-You-Stronger_001_1080p.mp4` | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 3 | What If You Found a Settings Menu for Your Body? | 13:45 | `YTSave.to_YouTube_Media_5v81BcXTu-Q_What-IF-You-Found-a-Settings-Menu-for-Your-Body_001_1080p.mp4` | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 4 | What If You Went Back in Time to Finally Stand Up to Your Father? | 19:08 | `YTSave.to_YouTube_Media_aKqz92Ko0t8_What-If-You-Went-Back-in-Time-to-Finally-Stand-Up-to-Your-Father_001_1080p.mp4` | Kokishin | @kokishinmedia | `kokishinmedia.jpg` |
| 5 | What If You Were Born With a Billionaire's Brain? | 18:10 | `YTSave.to_YouTube_Media_yqMlTyDYPXE_What-If-You-Were-Born-With-a-Billionaire-s-Brain_001_1080p.mp4` | IFNation | @ifnation-f4z | `ifnation-f4z.jpg` |
| 6 | What If You Trained Beyond Human Limits and Became a God? | 20:37 | `YTSave.to_YouTube_Media_a16IZgSZarc_What-If-You-Trained-Beyond-Human-Limits-and-Became-a-God_001_1080p.mp4` | Reality Glitch | @HeyRealityGlitch | `HeyRealityGlitch.jpg` |
| 7 | What If a God Pretends to Be a Human? | 21:43 | `YTSave.to_YouTube_Media_ioxqMJA3sAA_What-If-a-God-Pretends-to-Be-a-Human_001_1080p.mp4` | Reality Glitch | @HeyRealityGlitch | `HeyRealityGlitch.jpg` |
| 8 | What If You Trained with 0% Vision for 10 Years? | 16:34 | `YTSave.to_YouTube_Media_FSssTlSJKvQ_What-If-You-Trained-with-0-Vision-for-10-Years-Animated-Film_001_1080p.mp4` | QExplainsStuff | @QExplainsStuff | `QExplainsStuff.jpg` |
| 9 | What If You Were Born With INFINITE IQ in a STRICT FAMILY? | 10:48 | `YTSave.to_YouTube_Media_cb9xcGojVWg_What-If-You-Were-Born-With-INFINITE-IQ-in-a-STRICT-FAMILY_001_1080p.mp4` | WHATIFLAB | @whatiflab469 | `whatiflab469.jpg` |
| 10 | What If You Could Alter Reality? | 25:44 | `YTSave.to_YouTube_Media_ZTP-qjfKBBo_What-IF-You-Could-Alter-Reality_001_1080p.mp4` | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 11 | What If You Could Shapeshift? | 22:06 | `YTSave.to_YouTube_Media_RxAhxw6Emec_What-IF-You-Could-Shapeshift_001_1080p.mp4` | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 12 | What If You Could Stop Time? | 10:10 | `YTSave.to_YouTube_Media_YznR5NmI3bc_What-IF-You-Could-Stop-Time_001_1080p.mp4` | IFOLOGY | @IFOLOGYFILMS | `IFOLOGYFILMS.jpg` |
| 13 | gravity (earlier download) | 18:54 | `gravity.mp4` | Miko | @MikoIf | `MikoIf.jpg` |
| 14 | time (earlier download) | 35:27 | `time.mp4` | Miko | @MikoIf | `MikoIf.jpg` |

Total: 4:29:23. All sources tested: 1920x1080, 30 fps, H.264 yuv420p.

Do **not** include the extra `100-YEARS-of-Training` download; it is not part
of this compilation.

### Logos — 8 files

All are small JPGs (5–20 KB), in `/mnt/shared/MyFiles/Downloads/` on the
Linux laptop:

`NikoIf.jpg`, `MikoIf.jpg`, `kokishinmedia.jpg`, `ifnation-f4z.jpg`,
`HeyRealityGlitch.jpg`, `QExplainsStuff.jpg`, `whatiflab469.jpg`,
`IFOLOGYFILMS.jpg`

### How to move the media

- **LocalSend** (installed on the Linux laptop): both laptops on the same Wi-Fi.
  On Linux: open the app from the menu or run
  `flatpak run org.localsend.localsend_app`. The Windows laptop needs the
  Windows LocalSend app to show up in the device list. Without the app, use
  **Share via link** in the Linux app and download from the Windows browser.
- **Gofile** (gofile.io) also works: zip all media into one folder and share
  the link. Download it on the build laptop soon.

Suggested folder layout on the build laptop:

```
stickcomp-media/
  videos/   (14 mp4 files)
  logos/    (8 jpg files)
```

## Machine notes

- **Linux laptop (current):** Intel Pentium Silver N6000, 4 cores at 1.1 GHz,
  2.7 GB RAM, no swap, no hardware encoder (`/dev/dri` absent), ~19 GB free disk.
  Measured 1080p H.264 encode speed:
  - `superfast`, crf 23: ~16 fps
  - `veryfast`, crf 24: ~11 fps
  - `ultrafast`: ~27 fps, but ~1.4 MB/s output (too big: 20+ GB)
  Full 4.5 h video would take ~9–10 h here. Use `superfast` if forced to render
  here, and render in pieces.
- **Build laptop (other one):** 8–12 GB RAM, Intel graphics, faster CPU.
  From notes: expected 4–8x faster on CPU alone; hardware encoding untested.
  Rough estimates: ~1.5–3 h CPU-only, or ~30–60 min if Intel Quick Sync works.
  **These are guesses until measured.**

## First steps on the build laptop

1. Read this file and `NOTES.md`.
2. Put the 14 videos and 8 logos in one folder (see layout above).
3. Check tools: `ffmpeg -version`, `ffmpeg -encoders | grep -E "264|qsv"`,
   `fc-list | grep -i roboto` (Linux) or check Roboto in Windows fonts.
4. **Run a short benchmark before the full render.** Example 60 s sample:
   ```
   ffmpeg -ss 120 -t 60 -i VIDEO.mp4 -an -vf "scale=1920:1080,fps=30" \
     -c:v libx264 -preset superfast -crf 23 -y bench.mp4
   ```
   Also test hardware encode if present, e.g. `-c:v h264_qsv` (Intel Quick
   Sync). Measure real elapsed time and check the output looks correct.
   Record the result in this repo.
5. Confirm free disk: need ~4 GB media + output (~8–12 GB) + temp space (~10 GB).
6. Plan the render:
   - Option A (safer): render each story segment separately with its logo
     overlay and audio, then join with crossfades between segments. Keep a
     manifest of segment files and crossfade offsets.
   - Option B: use ffmpeg `xfade` + `acrossfade` chain, but only a few inputs at
     a time; do not build a 14-input graph in one command.
   - Fade length: pick 0.75 s or 1 s (test one first).
7. Suggested logo style (adjust after a visual check):
   - Corner: bottom-right, about 24 px margin.
   - Logo height: ~56–72 px, scaled with aspect kept.
   - Name + `@handle` next to it in Roboto, white, small (~24–28 px) with a
     soft shadow or dark strip so it stays readable.
   - Opacity: ~0.4 (`format=rgba,colorchannelmixer=aa=0.4` or overlay alpha).
   - Always visible for the whole story, fading out with the crossfade.
   - Story 1: show both `NikoIf.jpg` and `MikoIf.jpg` with their names/handles.
8. Render one full story as a test. Check audio sync, logo readability, fade.
9. Render all segments, join, verify duration (4:29:23 minus crossfade overlaps)
   and check several points across the final file.
10. Prepare YouTube description with all channels/handles linked, and the
    permission messages. Check Studio for "Limited ads" / "Reused content"
    after upload.

## Work state

- [ ] Media copied to build laptop
- [ ] Benchmark run and recorded
- [ ] Logo sizing/opacity checked visually on a test frame
- [ ] Test segment rendered (video + audio + crossfade + logo)
- [ ] All segments rendered
- [ ] Final joined video checked (duration, audio, fades, logos)
- [ ] Written permission from all 8 channels
- [ ] Description/credits written
- [ ] Uploaded (unlisted first, check processing)

## Open questions / notes

- Exact fade duration: 0.5–1 s, not chosen yet.
- Story order: table order is the plan; owner can change it.
- Logos are JPGs (no transparency). If a transparent look is needed, remove the
  background later or put them in a small rounded badge.
- Channel stats for some smaller channels are unknown; handles are recorded.
