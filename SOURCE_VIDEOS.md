# SOURCE VIDEOS — download list (read this too)

Status: **to download** on the other laptop.

This file is the main list of new source videos to download. It is a main
part of the repo docs: read it with `HANDOFF.md` and `README.md`.
The owner gets the creator logos by hand (see "Logos" below).

## Tool (use on the laptop that downloads the videos)

- youtube-dl git repo: https://github.com/ytdl-org/youtube-dl.git
- Do **not** install or clone youtube-dl in this repo. Use it on the
  download laptop only.
- Setup on the download laptop:

```bash
git clone https://github.com/ytdl-org/youtube-dl.git
cd youtube-dl
python3 youtube_dl/__main__.py --version
# or: pip install --upgrade youtube-dl
```

## Video list (13 links, 12 unique videos)

| # | Channel / name | Link | Video ID |
|---|----------------|------|----------|
| 1 | ifology | https://youtu.be/ZTP-qjfKBBo?si=mBDwiKv5lz3u9DYc | `ZTP-qjfKBBo` |
| 2 | ifnation | https://youtu.be/v62PtG5U4ko?si=jf03UodUv23bImhG | `v62PtG5U4ko` |
| 3 | what if hero | https://youtu.be/K6uibj37Wrg?si=FudNB9mUQqZARcF3 | `K6uibj37Wrg` |
| 4 | miko | https://youtu.be/3-SzJbF4MKo?si=LXdh3xhMzwWHDpQS | `3-SzJbF4MKo` |
| 5 | miko | https://youtu.be/3-SzJbF4MKo?si=v-5hhSh8TOk2BDP1 | `3-SzJbF4MKo` |
| 6 | reality glitch | https://youtu.be/qQMVg-TBks4?si=ZV2VD3T315DFoken | `qQMVg-TBks4` |
| 7 | what if limbo | https://youtu.be/uhqxy7a95do?si=-z9R2nbb4vwui9OR | `uhqxy7a95do` |
| 8 | miko | https://youtu.be/dHSBpNbpJAI?si=tvYpWv6TvQdaom2Z | `dHSBpNbpJAI` |
| 9 | reality glitch | https://youtu.be/V6whsoCS9_o?si=0BH2P953y4jMmTgA | `V6whsoCS9_o` |
| 10 | miko | https://youtu.be/SCJgAKyT3RM?si=3jZdelHn0oyKAPWo | `SCJgAKyT3RM` |
| 11 | ifology | https://youtu.be/kUY6LPPtM8U?si=uJtxvngry_WW3XXS | `kUY6LPPtM8U` |
| 12 | stick knows | https://youtu.be/iHlF5a2jons?si=SSqI8qNVdfvHoKOL | `iHlF5a2jons` |
| 13 | miko | https://youtu.be/sMPkT5DBa8A?si=kSSDlQd_c3-hW2Lr | `sMPkT5DBa8A` |

Note: rows 4 and 5 point to the same video ID (`3-SzJbF4MKo`) with two
different `si` values. It is probably one video pasted twice. Check row 5
before download; if it is a mistake, replace it with the right link.

## How to download (manual)

1. Open each link in a browser.
2. Save the video (up to 1080p, MP4) with a clear name, for example
   `<name>_<video-id>.mp4` (for example `ifology_ZTP-qjfKBBo.mp4`).
3. Keep all files in one folder (for example `Downloads/source_videos/`).
4. Put the files on the build laptop in `/mnt/shared/MyFiles/Downloads/`.
5. Update the file list and status in this file, `HANDOFF.md` and `NOTES.md`.

## How to download (auto, with youtube-dl)

Run this on the download laptop, in the folder for the videos (not in this
repo). Use the short names with underscores, no spaces.

```bash
# adjust if you call youtube_dl/__main__.py from the cloned repo
while read -r name url; do
  python3 youtube_dl/__main__.py \
    -f "bestvideo[height<=1080]+bestaudio/best[height<=1080]" \
    --merge-output-format mp4 \
    -o "${name}_%(id)s.%(ext)s" "$url"
done <<'EOF'
ifology https://youtu.be/ZTP-qjfKBBo
ifnation https://youtu.be/v62PtG5U4ko
what_if_hero https://youtu.be/K6uibj37Wrg
miko https://youtu.be/3-SzJbF4MKo
reality_glitch https://youtu.be/qQMVg-TBks4
what_if_limbo https://youtu.be/uhqxy7a95do
miko https://youtu.be/dHSBpNbpJAI
reality_glitch https://youtu.be/V6whsoCS9_o
miko https://youtu.be/SCJgAKyT3RM
ifology https://youtu.be/kUY6LPPtM8U
stick_knows https://youtu.be/iHlF5a2jons
miko https://youtu.be/sMPkT5DBa8A
EOF
```

The `si` part of the links is a YouTube share token. It is not needed for
download; the clean link (`https://youtu.be/<video-id>`) works.

Check that all files are MP4, 1920x1080, 30 fps if available, and that the
count matches the 12 unique videos.

## Logos

The owner gets the logos by hand. Do not guess handles or download logos
automatically yet.

- Already have (in `thumbnails/logos/`):
  `IFOLOGYFILMS.jpg`, `ifnation-f4z.jpg`, `MikoIf.jpg`,
  `HeyRealityGlitch.jpg`.
- Still needed for the new channels: **what if hero**, **what if limbo**,
  **stick knows**. (Handles are not known yet; add them when confirmed.)

## Done when

- [ ] All 12 unique videos downloaded on the other laptop
- [ ] Files copied to the build laptop (`/mnt/shared/MyFiles/Downloads/` or
      the chosen folder)
- [ ] File names and lengths added to `HANDOFF.md` / `NOTES.md`
- [ ] Logos for the 3 new channels added by the owner
