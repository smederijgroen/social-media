"""Riddersoft lanceringsfilm 1080x1350, 30 fps. Scenes -> losse mp4's -> concat -> muziek."""
import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1350, 30
BG = (7, 9, 14)
WHITE = (243, 243, 241)
STEEL = (143, 163, 183)
BLUE = (77, 145, 255)
MUTED = (120, 132, 148)
P = "/home/claude/promo"
SITE = "/home/claude/riddersoft/public"
LOGOS = "/mnt/user-data/uploads/Riddersoft/Logos"
OUT = f"{P}/scenes"
os.makedirs(OUT, exist_ok=True)
ENC = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an"]
BGHEX = "0x%02x%02x%02x" % BG


def font(name, size):
    return ImageFont.truetype(f"{P}/fonts/{name}.ttf", size)


def spaced(d, xy, text, f, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + tracking
    return x


def spaced_w(d, text, f, tracking):
    return sum(d.textlength(ch, font=f) + tracking for ch in text) - tracking


def layer(draw_fn, name, bg=None):
    im = Image.new("RGBA", (W, H), (*bg, 255) if bg else (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(im), im)
    im.save(f"{OUT}/{name}.png")
    return f"{OUT}/{name}.png"


def run(args, out):
    tmp = out.replace(".mp4", ".tmp.mp4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *args, *ENC, tmp])
    if r.returncode != 0:
        sys.exit(f"ffmpeg faalde: {out}")
    os.replace(tmp, out)


WX, WY, WW, WH = 40, 420, 1000, 562  # venster voor beeld


def card(num, eyebrow, title, caption):
    def fn(d, im):
        f_e = font("inter-500", 26)
        d.rectangle([WX, 150, WX + 6, 180], fill=BLUE)
        spaced(d, (WX + 24, 150), f"{num}  {eyebrow}", f_e, STEEL, 4)
        d.multiline_text((WX, 208), title, font=font("space-grotesk-500", 68), fill=WHITE, spacing=10)
        d.rectangle([WX - 1, WY - 1, WX + WW, WY + WH], outline=(46, 56, 70), width=1)
        d.multiline_text((WX, WY + WH + 44), caption, font=font("inter-400", 36), fill=MUTED, spacing=14)
        spaced(d, (WX, H - 96), "RIDDERSOFT.NL", font("inter-500", 24), (86, 98, 114), 6)
    return fn


def scene_window(n, dur, src_args, vf_src, num, eyebrow, title, caption):
    """Kaart met bewegend beeld in het venster."""
    bg = layer(lambda d, im: None, f"s{n}_bg", BG)
    txt = layer(card(num, eyebrow, title, caption), f"s{n}_txt")
    # het venster-gat moet transparant blijven: tekstlaag heeft daar niets
    fc = (f"[1:v]{vf_src},scale={WW}:{WH}:force_original_aspect_ratio=increase,crop={WW}:{WH},"
          f"fps={FPS},trim=duration={dur},setpts=PTS-STARTPTS[v];"
          f"[0:v]loop=-1:1,fps={FPS},trim=duration={dur}[b];[b][v]overlay={WX}:{WY}[c];"
          f"[2:v]loop=-1:1,fps={FPS},trim=duration={dur},fade=in:st=0.15:d=0.5:alpha=1[t];"
          f"[c][t]overlay=0:0,fade=in:st=0:d=0.35:color={BGHEX},fade=out:st={dur-0.35}:d=0.35:color={BGHEX},format=yuv420p")
    run(["-i", bg, *src_args, "-i", txt, "-filter_complex", fc], f"{OUT}/s{n}.mp4")


def scene_still(n, dur, fn):
    png = layer(fn, f"s{n}", BG)
    run(["-framerate", str(FPS), "-i", png, "-vf",
         f"format=yuv420p,loop=-1:1,trim=duration={dur},fade=in:st=0:d=0.5:color={BGHEX},fade=out:st={dur-0.4}:d=0.4:color={BGHEX}"],
        f"{OUT}/s{n}.mp4")


# ---------- S1: Blender logo-intro + woordmerk ----------
def s1_text(d, im):
    f = font("inter-400", 62)
    a, b = "RIDDER", "SOFT"
    tr = 22
    total = spaced_w(d, a + b, f, tr)
    x = (W - total) / 2
    x = spaced(d, (x, 1010), a, f, WHITE, tr)
    spaced(d, (x, 1010), b, f, STEEL, tr)
    t = "Websites, webapps en 3D-configurators"
    f2 = font("inter-400", 34)
    d.text(((W - d.textlength(t, font=f2)) / 2, 1128), t, font=f2, fill=MUTED)
    t = "voor vakbedrijven"
    d.text(((W - d.textlength(t, font=f2)) / 2, 1176), t, font=f2, fill=MUTED)


def s1(logo_mp4):
    txt = layer(s1_text, "s1_txt")
    dur = 6.0
    fc = (f"[1:v]loop=-1:1,fps={FPS},trim=duration={dur},fade=in:st=3.4:d=0.9:alpha=1[t];"
          f"[0:v]fps={FPS},trim=duration={dur},setpts=PTS-STARTPTS[v];"
          f"[v][t]overlay=0:0,fade=in:st=0:d=0.4,fade=out:st={dur-0.4}:d=0.4:color={BGHEX},format=yuv420p")
    run(["-i", logo_mp4, "-i", txt, "-filter_complex", fc], f"{OUT}/s1.mp4")


# ---------- S2: herkomst ----------
def s2(d, im):
    d.rectangle([WX, 470, WX + 6, 500], fill=BLUE)
    spaced(d, (WX + 24, 470), "WAAR HET BEGON", font("inter-500", 26), STEEL, 4)
    d.multiline_text((WX, 540), "Begonnen in\nonze eigen\nsmederij.", font=font("space-grotesk-500", 104), fill=WHITE, spacing=14)
    d.multiline_text((WX, 930), "Wat daar werkt, bouwen we nu\nook voor andere vakbedrijven.", font=font("inter-400", 40), fill=MUTED, spacing=16)


# ---------- S6: beloftes ----------
def s6(d, im):
    d.rectangle([WX, 232, WX + 6, 262], fill=BLUE)
    spaced(d, (WX + 24, 232), "ONZE AFSPRAKEN", font("inter-500", 26), STEEL, 4)
    d.multiline_text((WX, 286), "Vier beloftes\nop papier.", font=font("space-grotesk-500", 84), fill=WHITE, spacing=10)
    y = 590
    for i, t in enumerate(["Vaste prijs vooraf", "12 maanden gratis herstel", "Code en data van u", "Reactie binnen 1 werkdag"]):
        d.line([WX, y - 26, W - WX, y - 26], fill=(40, 48, 60), width=1)
        d.text((WX, y), f"0{i+1}", font=font("inter-500", 30), fill=BLUE)
        d.text((WX + 96, y - 12), t, font=font("space-grotesk-500", 52), fill=WHITE)
        y += 132
    d.line([WX, y - 26, W - WX, y - 26], fill=(40, 48, 60), width=1)
    spaced(d, (WX, H - 96), "RIDDERSOFT.NL", font("inter-500", 24), (86, 98, 114), 6)


# ---------- S7: slot ----------
def s7(d, im):
    lg = Image.open(f"{LOGOS}/riddersoft-logo-gestapeld-voor-donker.png").convert("RGBA")
    lw = 560
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, ((W - lw) // 2, 190))
    f = font("space-grotesk-500", 68)
    for i, t in enumerate(["Gratis aanvraag-scan.", "Rapport binnen 48 uur."]):
        d.text(((W - d.textlength(t, font=f)) / 2, 770 + i * 86), t, font=f, fill=WHITE)
    f2 = font("inter-500", 44)
    t = "riddersoft.nl"
    tw = d.textlength(t, font=f2)
    x0 = (W - tw) / 2
    d.rectangle([x0 - 44, 1020, x0 + tw + 44, 1108], outline=BLUE, width=2)
    d.text((x0, 1036), t, font=f2, fill=WHITE)
    t = "Papendrecht  ·  06 12 26 30 12"
    f3 = font("inter-400", 30)
    d.text(((W - d.textlength(t, font=f3)) / 2, 1170), t, font=f3, fill=MUTED)


def main(logo_mp4):
    s1(logo_mp4)
    scene_still(2, 3.4, s2)
    scene_window(3, 4.2, ["-ss", "0.3", "-i", f"{SITE}/video/riddersoft-hero.mp4"], "setpts=PTS/1.25",
                 "01", "WEBSITES", "Websites die\naanvragen opleveren.", "Met eigen beheer voor teksten,\nfoto's en projecten.")
    # configurators: twee schermen na elkaar
    a = f"{SITE}/img/configurators/dvs-deur.jpg"; b = f"{SITE}/img/configurators/sp-poort.jpg"
    run(["-loop", "1", "-t", "2.3", "-i", a, "-loop", "1", "-t", "2.3", "-i", b, "-filter_complex",
         f"[0:v]scale=1300:-2,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=69:s=1200x676:fps={FPS}[x];"
         f"[1:v]scale=1300:-2,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=69:s=1200x676:fps={FPS}[y];"
         f"[x][y]xfade=transition=fade:duration=0.4:offset=1.9,format=yuv420p"], f"{OUT}/cfg.mp4")
    scene_window(4, 4.2, ["-i", f"{OUT}/cfg.mp4"], "null",
                 "02", "3D-CONFIGURATORS", "Uw klant stelt\nzelf samen.", "In de browser, ook op de telefoon.\nDe aanvraag komt compleet binnen.")
    scene_window(5, 4.2, ["-ss", "3", "-i", f"{SITE}/video/3d/kantoor-glaswanden-dordrecht-rondleiding.mp4"], "setpts=PTS/1.6",
                 "03", "3D-TEKENWERK", "Eerst zien,\ndan bouwen.", "Renders, animaties en\nwerktekeningen op maat.")
    scene_still(6, 4.2, s6)
    scene_still(7, 4.6, s7)
    lst = f"{OUT}/list.txt"
    open(lst, "w").write("".join(f"file '{OUT}/s{i}.mp4'\n" for i in range(1, 8)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{P}/film-stil.mp4"], check=True)


if __name__ == "__main__":
    main(sys.argv[1])
