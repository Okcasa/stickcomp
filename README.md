# stickcomp

Working repo for one YouTube compilation video:

**`4 Hours of "What If" Money Stories to Fall Asleep To`**

14 credited stick-animation stories, 1920x1080, 4:09:08 total.
**Status:** posted public on YouTube (December 2026).

This repo holds only notes, plans and scripts. **No video, image, logo or render
files go here.** The media is already on the build laptop.

## Start here

Read **`HANDOFF.md`** first. It has the full state, the exact media file names,
the build rules and the first steps to run on the build laptop.

- `SOURCE_VIDEOS.md` — main source-video download list (13 links, 12 unique videos), download tool (youtube-dl git link), manual and auto steps, logo notes. Read it with `HANDOFF.md`.
- `HANDOFF.md` — main handoff and to-do list for the build laptop
- `PUBLISH_KIT_What-If-Money-Stories.md` — posted publish kit: title, description, chapters, creator credits/links, thumbnail list, upload checklist
  - Naming rule: one publish kit per upload, named `PUBLISH_KIT_<Video-Name>.md` (do not use the generic `PUBLISH_KIT.md` name again)
- `NOTES.md` — early planning notes (title, story table, open points)
- `thumbnails/` — local thumbnail + intro/ending build folder (scripts, fonts; art/logos/final JPG and previews stay out of git). `make_screens.py` builds the intro, ending and quick test stills; the full intro/ending process is in `HANDOFF.md`.
