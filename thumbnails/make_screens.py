#!/usr/bin/env python3
"""Build preview intro + ending screens for the What If compilation.

Uses the same base art, Poppins ExtraBold text effect and sleep look as the
thumbnail. Writes two separate 1920x1080 30fps MP4 previews (with soft audio)
into thumbnails/out/. Does not touch the main compilation video.
"""
import os
import sys
import math
import subprocess
import wave
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_thumb_v2 import text_line, fit_size, FONT  # noqa: E402

ART = os.path.join(HERE, "art_v2", "v2_03_stickman.jpg")
OUT = os.path.join(HERE, "out")
W, H = 1920, 1080
FPS = 30
BODY_FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BODY_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
POPPINS_MEDIUM = os.path.join(HERE, "fonts", "Poppins-Medium.ttf")
POPPINS_SEMIBOLD = os.path.join(HERE, "fonts", "Poppins-SemiBold.ttf")
LOGOS = os.path.join(HERE, "logos")
LAV = (222, 214, 242)
PALE = (190, 176, 220)
WARM = (255, 241, 190)
CREATORS = [
    ("Niko", "@NikoIf", "NikoIf.jpg"),
    ("Miko", "@MikoIf", "MikoIf.jpg"),
    ("Kokishin", "@kokishinmedia", "kokishinmedia.jpg"),
    ("IFNation", "@ifnation-f4z", "ifnation-f4z.jpg"),
    ("Reality Glitch", "@HeyRealityGlitch", "HeyRealityGlitch.jpg"),
    ("QExplainsStuff", "@QExplainsStuff", "QExplainsStuff.jpg"),
    ("WHATIFLAB", "@whatiflab469", "whatiflab469.jpg"),
    ("IFOLOGY", "@IFOLOGYFILMS", "IFOLOGYFILMS.jpg"),
]


def smoothstep(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3.0 - 2.0 * x)


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def make_bg(art_path=ART):
    im = Image.open(art_path).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5))
    # left shade for readable text, like the thumbnail
    shade = Image.new("L", (W, H), 0)
    px = shade.load()
    width, strength = 1180, 88
    for x in range(width):
        a = int(strength * ((1.0 - x / width) ** 1.6))
        for y in range(H):
            px[x, y] = a
    dark = Image.new("RGB", (W, H), (4, 6, 20))
    im = Image.composite(dark, im, shade)
    arr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR).astype(np.float32)
    # soft vignette
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
    vig = np.clip(1.0 - 0.28 * np.clip((r - 0.55) / 0.55, 0, 1) ** 1.5, 0, 1)
    arr *= vig[..., None]
    return arr


def soft_text(text, size, color=(235, 229, 247), font_path=None, shadow=0.55):
    """Clean text with a soft dark shadow, for small body/credit lines."""
    font = ImageFont.truetype(font_path or POPPINS_MEDIUM, size)
    bb = font.getbbox(text)
    iw, ih = bb[2] - bb[0], bb[3] - bb[1]
    pad = 14
    lw, lh = iw + pad * 2, ih + pad * 2
    mask = Image.new("L", (lw, lh), 0)
    ImageDraw.Draw(mask).text((pad - bb[0], pad - bb[1]), text, font=font, fill=255)
    sh = ImageChops.offset(mask, 2, 3).filter(ImageFilter.GaussianBlur(4))
    out = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    shadow_img = Image.new("RGBA", (lw, lh), (5, 3, 15, 0))
    shadow_img.putalpha(sh.point(lambda p: int(p * shadow)))
    out.alpha_composite(shadow_img)
    col = Image.new("RGBA", (lw, lh), color + (255,))
    txt = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    txt.paste(col, (0, 0), mask)
    out.alpha_composite(txt)
    return np.array(out), pad, iw, ih


def make_text_sprite(text, x, y, size, max_w=None, depth=(8, 11)):
    img, pad, iw, ih, used = text_line(text, size, depth=depth, max_w=max_w)
    arr = np.array(img)
    print(f"text {text!r}: size={used} ink={iw}x{ih} at ({x},{y})")
    return {"arr": arr, "x": x - pad, "y": y - pad}


def make_soft_sprite(text, x, y, size, color=LAV, font_path=None):
    img, pad, iw, ih = soft_text(text, size, color=color, font_path=font_path)
    print(f"soft {text!r}: size={size} ink={iw}x{ih} at ({x},{y})")
    return {"arr": img, "x": x - pad, "y": y - pad}


def make_avatar(path, x, y, size=52, radius=13):
    """Round-square creator logo with a thin lavender ring and soft shadow."""
    scale = 4
    S = size * scale
    im = Image.open(path).convert("RGB").resize((S, S), Image.LANCZOS)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=radius * scale, fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(im, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((1, 1, S - 2, S - 2), radius=radius * scale,
                        outline=(205, 188, 240, 170), width=scale)
    img = img.resize((size, size), Image.LANCZOS)
    pad = 8
    canvas = Image.new("RGBA", (size + pad * 2, size + pad * 2), (0, 0, 0, 0))
    sh_mask = Image.new("L", (size + pad * 2, size + pad * 2), 0)
    sh_mask.paste(mask.resize((size, size), Image.LANCZOS), (pad, pad + 2))
    sh_mask = sh_mask.filter(ImageFilter.GaussianBlur(5))
    sh = Image.new("RGBA", (size + pad * 2, size + pad * 2), (4, 3, 14, 0))
    sh.putalpha(sh_mask.point(lambda p: int(p * 0.5)))
    canvas.alpha_composite(sh)
    canvas.alpha_composite(img, (pad, pad))
    return {"arr": np.array(canvas), "x": x - pad, "y": y - pad}


def make_crescent(radius=38):
    s = int(radius * 3.2)
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    cx = cy = s / 2
    yy, xx = np.mgrid[0:s, 0:s].astype(np.float32)
    d1 = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    d2 = np.sqrt((xx - (cx + radius * 0.52)) ** 2 + (yy - (cy - radius * 0.16)) ** 2)
    m1 = np.clip((radius - d1) / 1.5, 0, 1)
    m2 = np.clip((radius * 0.9 - d2) / 1.5, 0, 1)
    mask = np.clip(m1 - m2, 0, 1)
    halo = cv2.GaussianBlur((mask * 255).astype(np.uint8), (0, 0), radius * 0.32).astype(np.float32) / 255.0
    rgba = np.zeros((s, s, 4), dtype=np.uint8)
    rgba[..., 0] = WARM[0]
    rgba[..., 1] = WARM[1]
    rgba[..., 2] = WARM[2]
    halo_col = np.array([255, 226, 150], dtype=np.float32)
    rgb = np.zeros((s, s, 3), dtype=np.float32)
    rgb[..., 0] = rgba[..., 0]
    rgb[..., 1] = rgba[..., 1]
    rgb[..., 2] = rgba[..., 2]
    a = mask + halo * 0.25 * (1 - mask)
    rgb = (rgb * mask[..., None] + halo_col[None, None, :] * (halo * 0.25 * (1 - mask))[..., None])
    rgb = rgb / np.maximum(a[..., None], 1e-5)
    out = np.zeros((s, s, 4), dtype=np.uint8)
    out[..., :3] = np.clip(rgb, 0, 255).astype(np.uint8)
    out[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def make_pill(text, x, y, size=25):
    font = ImageFont.truetype(POPPINS_SEMIBOLD, size)
    bb = font.getbbox(text)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    padx, pady = 34, 20
    pw, ph = tw + padx * 2, th + pady * 2
    img = Image.new("RGBA", (pw + 16, ph + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    box = (8, 6, 8 + pw, 6 + ph)
    d.rounded_rectangle(box, radius=ph // 2, fill=(22, 12, 45, 175),
                        outline=(132, 106, 180, 220), width=2)
    d.text((8 + padx - bb[0], 6 + pady - bb[1]), text, font=font, fill=(240, 235, 250, 255))
    print(f"pill {text!r}: {pw}x{ph} at ({x},{y})")
    return {"arr": np.array(img), "x": x - 8, "y": y - 6}


def composite_sprite(frame, spr, t, t_in, dur=0.7, slide=24, alpha=1.0, hold=True):
    if t < t_in:
        return
    p = ease_out((t - t_in) / dur)
    op = alpha * smoothstep(min(1.0, (t - t_in) / dur))
    if op <= 0:
        return
    arr = spr["arr"]
    h, w = arr.shape[:2]
    x0 = spr["x"]
    y0 = spr["y"] + int(round((1 - p) * slide))
    if x0 < 0 or y0 < 0 or x0 + w > W or y0 + h > H:
        return
    a = (arr[..., 3].astype(np.float32) / 255.0) * op
    # sprites are RGBA (PIL); frames are BGR
    rgb = arr[..., :3][..., ::-1].astype(np.float32)
    roi = frame[y0:y0 + h, x0:x0 + w]
    a3 = a[..., None]
    frame[y0:y0 + h, x0:x0 + w] = roi * (1 - a3) + rgb * a3


def make_audio(path, dur, chords):
    sr = 48000
    n = int(sr * dur)
    t = np.arange(n, dtype=np.float32) / sr
    left = np.zeros(n, dtype=np.float32)
    right = np.zeros(n, dtype=np.float32)
    seg = dur / len(chords)
    xf = 1.6
    for ci, chord in enumerate(chords):
        start = ci * seg - xf / 2
        env = np.zeros(n, dtype=np.float32)
        lo = max(0, int(start * sr))
        hi = min(n, int((start + seg + xf) * sr))
        if hi <= lo:
            continue
        tt = t[lo:hi]
        e = np.clip((tt - start) / xf, 0, 1) * np.clip((start + seg + xf - tt) / xf, 0, 1)
        env[lo:hi] = e
        for ni, f in enumerate(chord):
            vibr = 1.0 + 0.0015 * np.sin(2 * np.pi * (0.11 + ni * 0.013) * t + ni)
            phase = 2 * np.pi * f * np.cumsum(vibr) / sr
            amp = 0.22 / len(chord)
            tone = np.sin(phase) + 0.16 * np.sin(2 * phase + 0.4) + 0.06 * np.sin(3 * phase)
            lfo = 0.78 + 0.22 * np.sin(2 * np.pi * (0.07 + ni * 0.017) * t + ni * 1.3)
            sig = tone * lfo * env * amp
            pan = 0.5 + 0.16 * math.sin(ni * 1.7 + ci)
            left += sig * math.cos(pan * math.pi / 2)
            right += sig * math.sin(pan * math.pi / 2)
    # gentle multi-tap echo for softness
    for delay, gain in ((0.19, 0.28), (0.37, 0.18), (0.61, 0.10)):
        d = int(delay * sr)
        left[d:] += left[:-d] * gain
        right[d:] += right[:-d] * gain
    # fades
    fi = int(0.8 * sr)
    fo = int(1.6 * sr)
    ramp = np.ones(n, dtype=np.float32)
    ramp[:fi] = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi))
    ramp[-fo:] = 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fo))
    left *= ramp
    right *= ramp
    peak = max(np.max(np.abs(left)), np.max(np.abs(right)), 1e-6)
    target = 0.13
    left *= target / peak
    right *= target / peak
    stereo = np.stack([left, right], axis=1)
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def render_video(out_mp4, dur, bg, items, audio_path, zoom=(1.0, 1.045), fade_in=0.8, fade_out=1.4):
    nframes = int(round(dur * FPS))
    cmd = [
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", audio_path,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        "-metadata", "title=Preview screen", out_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    bg_h, bg_w = bg.shape[:2]
    for i in range(nframes):
        t = i / FPS
        p = t / dur
        z = zoom[0] + (zoom[1] - zoom[0]) * smoothstep(p)
        cw, ch = int(round(bg_w / z)), int(round(bg_h / z))
        x0 = (bg_w - cw) // 2
        y0 = (bg_h - ch) // 2
        frame = cv2.resize(bg[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)
        if frame.dtype != np.float32:
            frame = frame.astype(np.float32)
        for item in items:
            composite_sprite(frame, item["spr"], t, item["t_in"], item.get("dur", 0.7),
                             item.get("slide", 24), item.get("alpha", 1.0))
        fade = 1.0
        if fade_in > 0 and t < fade_in:
            fade = smoothstep(t / fade_in)
        if t > dur - fade_out:
            fade = min(fade, smoothstep((dur - t) / fade_out))
        frame *= fade
        out = np.clip(frame, 0, 255).astype(np.uint8)
        proc.stdin.write(out.tobytes())
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg failed: {rc}")
    print("wrote", out_mp4)


def render_still(out_path, bg, items, t, zoom=(1.0, 1.0), dur=1.0):
    """Save one 1920x1080 JPG frame with all sprites active at time t."""
    bg_h, bg_w = bg.shape[:2]
    p = max(0.0, min(1.0, t / dur))
    z = zoom[0] + (zoom[1] - zoom[0]) * smoothstep(p)
    cw, ch = int(round(bg_w / z)), int(round(bg_h / z))
    x0 = (bg_w - cw) // 2
    y0 = (bg_h - ch) // 2
    frame = cv2.resize(bg[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    for item in items:
        composite_sprite(frame, item["spr"], t, item["t_in"], item.get("dur", 0.7),
                         item.get("slide", 24), item.get("alpha", 1.0))
    out = np.clip(frame, 0, 255).astype(np.uint8)
    cv2.imwrite(out_path, out, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
    print("wrote", out_path)


def build_intro_items():
    title1 = make_text_sprite("4 HOURS", 96, 205, 230, max_w=985, depth=(12, 16))
    title2 = make_text_sprite("OF WHAT IF", 102, 432, 150, max_w=830, depth=(8, 11))
    title3 = make_text_sprite("STICK STORIES", 106, 592, 112, max_w=715, depth=(6, 8))
    sub = make_soft_sprite("14 COZY STORIES TO FALL ASLEEP TO", 108, 726, 30, color=LAV, font_path=POPPINS_SEMIBOLD)
    label = make_soft_sprite("STORIES BY 8 CREATORS", 108, 792, 21, color=PALE, font_path=POPPINS_SEMIBOLD)
    items = [
        {"spr": title1, "t_in": 0.7, "dur": 0.8, "slide": 28},
        {"spr": title2, "t_in": 1.15, "dur": 0.8, "slide": 24},
        {"spr": title3, "t_in": 1.55, "dur": 0.8, "slide": 20},
        {"spr": sub, "t_in": 2.45, "dur": 0.8, "slide": 14, "alpha": 0.92},
        {"spr": label, "t_in": 2.95, "dur": 0.7, "slide": 10, "alpha": 0.82},
    ]
    for i, (_, _, logo) in enumerate(CREATORS):
        av = make_avatar(os.path.join(LOGOS, logo), 108 + i * 58, 826, size=44, radius=11)
        items.append({"spr": av, "t_in": 3.1 + i * 0.05, "dur": 0.7, "slide": 10, "alpha": 0.96})
    return items


def build_intro(bg):
    dur = 7.0
    items = build_intro_items()
    wav = os.path.join(OUT, "_intro_audio.wav")
    make_audio(wav, dur, [
        [130.81, 196.00, 261.63, 329.63, 587.33],
        [110.00, 164.81, 261.63, 392.00, 493.88],
    ])
    render_video(os.path.join(OUT, "intro_preview.mp4"), dur, bg, items, wav, zoom=(1.0, 1.045))


def build_ending_items():
    t1 = make_text_sprite("THANKS FOR", 96, 116, 126, max_w=840, depth=(8, 11))
    t2 = make_text_sprite("WATCHING", 100, 224, 186, max_w=950, depth=(11, 15))
    sleep = make_text_sprite("SLEEP WELL", 104, 462, 84, max_w=510, depth=(5, 7))
    cr_label = make_soft_sprite("STORIES BY THE ORIGINAL CREATORS", 106, 584, 24,
                               color=PALE, font_path=POPPINS_SEMIBOLD)
    note = make_soft_sprite("Full creator links are in the description.", 106, 904, 23,
                            color=PALE, font_path=POPPINS_MEDIUM)
    pill = make_pill("Subscribe for more cozy stories", 106, 948, size=25)
    moon = make_crescent(38)
    moon_spr = {"arr": np.array(moon), "x": 626, "y": 448}
    items = [
        {"spr": t1, "t_in": 0.6, "dur": 0.8, "slide": 26},
        {"spr": t2, "t_in": 1.0, "dur": 0.85, "slide": 28},
        {"spr": sleep, "t_in": 1.8, "dur": 0.8, "slide": 18},
        {"spr": moon_spr, "t_in": 1.85, "dur": 0.8, "slide": 12},
        {"spr": cr_label, "t_in": 2.55, "dur": 0.7, "slide": 12, "alpha": 0.9},
    ]
    col_x = [106, 560]
    row_y = [622, 690, 758, 826]
    for i, (name, handle, logo) in enumerate(CREATORS):
        cx = col_x[i % 2]
        cy = row_y[i // 2]
        t_in = 2.85 + (i // 2) * 0.13 + (i % 2) * 0.05
        avatar = make_avatar(os.path.join(LOGOS, logo), cx, cy, size=52)
        name_spr = make_soft_sprite(name, cx + 68, cy - 4, 27, color=(241, 237, 251),
                                    font_path=POPPINS_SEMIBOLD)
        handle_spr = make_soft_sprite(handle, cx + 68, cy + 26, 19, color=(177, 163, 208),
                                      font_path=POPPINS_MEDIUM)
        items.extend([
            {"spr": avatar, "t_in": t_in, "dur": 0.7, "slide": 14, "alpha": 0.98},
            {"spr": name_spr, "t_in": t_in, "dur": 0.7, "slide": 12, "alpha": 0.97},
            {"spr": handle_spr, "t_in": t_in + 0.05, "dur": 0.7, "slide": 10, "alpha": 0.92},
        ])
    items.extend([
        {"spr": note, "t_in": 4.05, "dur": 0.7, "slide": 10, "alpha": 0.88},
        {"spr": pill, "t_in": 4.65, "dur": 0.8, "slide": 14, "alpha": 0.96},
    ])
    return items


def build_ending(bg):
    dur = 13.0
    items = build_ending_items()
    wav = os.path.join(OUT, "_ending_audio.wav")
    make_audio(wav, dur, [
        [130.81, 196.00, 261.63, 329.63, 493.88],
        [110.00, 164.81, 261.63, 392.00, 440.00],
        [87.31, 174.61, 220.00, 261.63, 329.63],
        [130.81, 196.00, 261.63, 329.63, 587.33],
    ])
    render_video(os.path.join(OUT, "ending_preview.mp4"), dur, bg, items, wav, zoom=(1.05, 1.0), fade_out=2.0)


if __name__ == "__main__":
    # Usage: make_screens.py [all|intro|ending|stills] [--art IMAGE] [--out DIR]
    #   stills : quick 1920x1080 JPG test frames (intro_still.jpg, ending_still.jpg)
    #   --art  : background image (default thumbnails/art_v2/v2_03_stickman.jpg)
    #   --out  : output folder (default thumbnails/out)
    argv = sys.argv[1:]
    art_path, out_dir, which = ART, OUT, "all"
    i = 0
    while i < len(argv):
        if argv[i] == "--art" and i + 1 < len(argv):
            art_path = argv[i + 1]
            i += 2
        elif argv[i] == "--out" and i + 1 < len(argv):
            out_dir = argv[i + 1]
            i += 2
        else:
            which = argv[i]
            i += 1
    OUT = out_dir
    os.makedirs(OUT, exist_ok=True)
    print("background:", art_path)
    bg = make_bg(art_path)
    if which == "stills":
        render_still(os.path.join(OUT, "intro_still.jpg"), bg, build_intro_items(),
                     5.4, zoom=(1.0, 1.045), dur=7.0)
        render_still(os.path.join(OUT, "ending_still.jpg"), bg, build_ending_items(),
                     6.2, zoom=(1.05, 1.0), dur=13.0)
    else:
        if which in ("all", "intro"):
            build_intro(bg)
        if which in ("all", "ending"):
            build_ending(bg)
