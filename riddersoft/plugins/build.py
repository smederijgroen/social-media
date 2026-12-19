"""Riddersoft reel: WordPress-plugins op maat. 1080x1350, 30 fps, rustig tempo.
Bron: promovideo's van plugin.riddersoft.nl (output/bron/riddersoft-plugins).
Gebruik: python3 build.py <repo-root> <uit.mp4>"""
import subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont

ROOT, OUT = sys.argv[1], sys.argv[2]
SRC = f"{ROOT}/output/bron/riddersoft-plugins"
TMP = "/tmp/claude-0/rs"
os.makedirs(TMP, exist_ok=True)
W, H, FPS = 1080, 1350, 30
BG = (7, 9, 14)
WHITE = (243, 243, 241)
STEEL = (143, 163, 183)
BLUE = (77, 145, 255)
MUTED = (120, 132, 148)
FD = "/usr/share/fonts/opentype/inter"


def font(name, size):
    return ImageFont.truetype(f"{FD}/{name}.otf", size)


F_EYE = font("Inter-Medium", 26)
F_TITLE = font("InterDisplay-Medium", 62)
F_SUB = font("Inter-Regular", 34)
F_FOOT = font("Inter-Medium", 22)


def frame_at(video, t):
    p = f"{TMP}/{os.path.basename(video)}-{t}.png"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", f"{SRC}/{video}", "-frames:v", "1", p], check=True)
    return Image.open(p).convert("RGB")


def card(video, t, box, width):
    im = frame_at(video, t).crop(box)
    s = width / im.width
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=round(12 * s), fill=255)
    im.putalpha(m)
    return im


def spaced(d, xy, text, f, fill, tr):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tr


def spaced_w(d, text, f, tr):
    return sum(d.textlength(ch, font=f) + tr for ch in text) - tr


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def base(eyebrow, title, sub=None):
    im = Image.new("RGBA", (W, H), (*BG, 255))
    d = ImageDraw.Draw(im)
    d.rectangle([60, 110, 66, 140], fill=BLUE)
    spaced(d, (84, 110), eyebrow, F_EYE, STEEL, 4)
    d.multiline_text((60, 165), title, font=F_TITLE, fill=WHITE, spacing=12)
    if sub:
        d.multiline_text((60, 345), sub, font=F_SUB, fill=MUTED, spacing=10)
    fw = spaced_w(d, "RIDDERSOFT.NL", F_FOOT, 5)
    spaced(d, ((W - fw) / 2, 1280), "RIDDERSOFT.NL", F_FOOT, MUTED, 5)
    return im


def scene_cards(eyebrow, title, cards, dur):
    """cards: lijst (img, y, starttijd). Kaarten schuiven rustig 30 px omhoog en faden in."""
    bg = base(eyebrow, title)
    for i in range(round(dur * FPS)):
        t = i / FPS
        f = bg.copy()
        for img, y, t0 in cards:
            a = ease((t - t0) / 0.8)
            if a <= 0:
                continue
            c = img.copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a)))
            f.alpha_composite(c, ((W - c.width) // 2, int(y + 30 * (1 - a))))
        yield f.convert("RGB")


def stack(cards, top=420, bottom=1240, gap=44):
    total = sum(c.height for c in cards) + gap * (len(cards) - 1)
    y = top + (bottom - top - total) / 2
    out = []
    for c in cards:
        out.append(y)
        y += c.height + gap
    return out


def scene_text(eyebrow, title, sub, dur, extra=None):
    bg = base(eyebrow, title, sub)
    for i in range(round(dur * FPS)):
        t = i / FPS
        f = bg.copy()
        if extra:
            extra(f, t)
        yield f.convert("RGB")


# --- scènes ---
scenes = []

# 1. Hook
chips = ["RidderSEO", "RidderShield", "Webshopwet"]


def hook_extra(f, t):
    d = ImageDraw.Draw(f)
    fc = font("Inter-Medium", 40)
    for k, name in enumerate(chips):
        a = ease((t - 1.2 - 0.6 * k) / 0.7)
        if a <= 0:
            continue
        y = 560 + k * 130 + int(20 * (1 - a))
        col = tuple(int(BG[j] + (WHITE[j] - BG[j]) * a) for j in range(3))
        bc = tuple(int(BG[j] + ((46, 56, 70)[j] - BG[j]) * a) for j in range(3))
        d.rounded_rectangle([60, y, 600, y + 96], radius=14, outline=bc, width=2)
        d.rectangle([60, y + 30, 66, y + 66], fill=tuple(int(BG[j] + (BLUE[j] - BG[j]) * a) for j in range(3)))
        d.text((96, y + 24), name, font=fc, fill=col)


scenes.append(scene_text("WORDPRESS-PLUGINS", "Plugins op maat\nvoor WordPress.", "Wij bouwen ze zelf. Drie die we al maakten:", 5.0, hook_extra))

# 2. RidderSEO
c1 = card("ridderseo-promo.mp4", 13.5, (90, 270, 730, 446), 1000)
c2 = card("ridderseo-promo.mp4", 13.5, (770, 270, 1190, 651), 560)
ys = stack([c1, c2])
scenes.append(scene_cards("01  RIDDERSEO", "SEO-score en Google-\nvoorbeeld in de editor", [(c1, ys[0], 0.4), (c2, ys[1], 1.4)], 7.0))

# 3. RidderShield
c1 = card("riddershield-promo.mp4", 12.5, (90, 270, 790, 615), 1000)
c2 = card("riddershield-promo.mp4", 25.0, (190, 290, 1090, 456), 1000)
ys = stack([c1, c2])
scenes.append(scene_cards("02  RIDDERSHIELD", "Elke nacht een controle\nen een datalek-alarm", [(c1, ys[0], 0.4), (c2, ys[1], 1.6)], 7.0))

# 4. Webshopwet
c1 = card("webshopwet-promo.mp4", 13.0, (240, 280, 1040, 575), 1000)
c2 = card("webshopwet-promo.mp4", 23.0, (650, 280, 1190, 574), 800)
ys = stack([c1, c2])
scenes.append(scene_cards("03  WEBSHOPWET", "De Nederlandse regels\nvoor uw WooCommerce-shop", [(c1, ys[0], 0.4), (c2, ys[1], 1.6)], 7.0))

# 5. Slot
end = Image.open(f"{TMP}/end.png").convert("RGBA").crop((300, 180, 780, 620))
end = end.resize((round(end.width * 0.75), round(end.height * 0.75)), Image.LANCZOS)


def slot():
    ft = font("InterDisplay-Medium", 58)
    fs = font("Inter-Regular", 36)
    fb = font("Inter-SemiBold", 40)
    for i in range(round(6.5 * FPS)):
        t = i / FPS
        f = Image.new("RGBA", (W, H), (*BG, 255))
        d = ImageDraw.Draw(f)
        a1, a2, a3 = ease(t / 0.8), ease((t - 1.0) / 0.8), ease((t - 2.0) / 0.8)
        e = end.copy()
        e.putalpha(e.getchannel("A").point(lambda v: int(v * a1)))
        f.alpha_composite(e, ((W - e.width) // 2, 120))
        mix = lambda c, a: tuple(int(BG[j] + (c[j] - BG[j]) * a) for j in range(3))
        for k, line in enumerate(["Een plugin die precies doet", "wat uw bedrijf nodig heeft?"]):
            w = d.textlength(line, font=ft)
            d.text(((W - w) / 2, 520 + k * 76), line, font=ft, fill=mix(WHITE, a1))
        for k, line in enumerate(["Wij bouwen hem op maat.", "Vaste prijs vooraf."]):
            w = d.textlength(line, font=fs)
            d.text(((W - w) / 2, 740 + k * 54), line, font=fs, fill=mix(STEEL, a2))
        bw = d.textlength("riddersoft.nl", font=fb)
        x0 = (W - bw) / 2 - 44
        d.rectangle([x0, 950, x0 + bw + 88, 1040], outline=mix(BLUE, a3), width=2)
        d.text((x0 + 44, 970), "riddersoft.nl", font=fb, fill=mix(WHITE, a3))
        foot = "Papendrecht"
        w = d.textlength(foot, font=F_FOOT)
        d.text(((W - w) / 2, 1110), foot, font=font("Inter-Regular", 28), fill=mix(MUTED, a3))
        yield f.convert("RGB")


scenes.append(slot())

def _mix(held, g):
    for k, fr in enumerate(g):
        if k < len(held):
            fr = Image.blend(held[k], fr, (k + 1) / (len(held) + 1))
        yield fr


# --- aan elkaar met korte crossfade (0,5 s), gestreamd ---
XF = 15
vid = f"{TMP}/plugins-video.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", vid], stdin=subprocess.PIPE)
n = 0
tail = []
for si, sc in enumerate(scenes):
    for k, fr in enumerate(sc):
        tail.append(fr)
        if len(tail) > XF:
            p.stdin.write(tail.pop(0).tobytes()); n += 1
    # tail bevat nu de laatste XF frames van deze scène; die worden met de volgende gemengd
    if si < len(scenes) - 1:
        held, tail = tail, []
        nxt = scenes[si + 1]
        scenes[si + 1] = _mix(held, nxt)
for fr in tail:
    p.stdin.write(fr.tobytes()); n += 1
p.stdin.close(); p.wait()
dur = n / FPS
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-ss", "47.9", "-i", f"{ROOT}/music/track.mp3",
                "-filter_complex", f"[1:a]afade=t=in:d=0.5,afade=t=out:st={dur-2.0:.2f}:d=2,atrim=0:{dur:.2f}[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], check=True)
print("klaar", OUT, f"{dur:.1f}s")
