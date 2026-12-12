"""Riddersoft promo v3: tekenfilm (Poly Haven-materialen) + websites + configurators + slot."""
import subprocess, os, sys
from PIL import Image, ImageDraw
from build import W, H, FPS, BG, WHITE, STEEL, BLUE, MUTED, P, ENC, BGHEX, WX, font, spaced, s6 as beloftes, s7 as slot, s1_text
import build2
from build2 import png, run, still, caption, titel_bureau, wie_wij_zijn, OUT

SITE = "/home/claude/riddersoft"

def kaart(eyebrow, title, img_path, label, idx, n, url=None):
    def fn(d, im):
        d.rectangle([WX, 150, WX + 6, 180], fill=BLUE)
        spaced(d, (WX + 24, 150), eyebrow, font("inter-500", 26), STEEL, 4)
        d.multiline_text((WX, 208), title, font=font("space-grotesk-500", 68), fill=WHITE, spacing=10)
        shot = Image.open(img_path).convert("RGB"); sw = 1000; sh = int(shot.height * sw / shot.width)
        shot = shot.resize((sw, sh), Image.LANCZOS)
        y0 = 430
        d.rounded_rectangle([WX - 1, y0 - 1, WX + sw, y0 + 52 + sh], radius=14, fill=(20, 24, 31), outline=(52, 62, 76), width=1)
        for i, c in enumerate(((237, 106, 94), (245, 191, 79), (98, 197, 84))):
            d.ellipse([WX + 22 + i * 26, y0 + 18, WX + 38 + i * 26, y0 + 34], fill=c)
        if url:
            d.rounded_rectangle([WX + 130, y0 + 11, WX + sw - 130, y0 + 41], radius=15, fill=(34, 40, 50))
            f = font("inter-400", 20); tw = d.textlength(url, font=f)
            d.text((WX + sw / 2 - tw / 2, y0 + 14), url, font=f, fill=(170, 182, 198))
        im.paste(shot, (WX, y0 + 52))
        yb = y0 + 52 + sh + 44
        d.text((WX, yb), label, font=font("space-grotesk-500", 52), fill=WHITE)
        t = f"{idx} / {n}"; f = font("inter-500", 28)
        d.text((W - WX - d.textlength(t, font=f), yb + 16), t, font=f, fill=BLUE)
        spaced(d, (WX, H - 96), "RIDDERSOFT.NL", font("inter-500", 24), (86, 98, 114), 6)
    return fn

def reeks(n, name, eyebrow, title, items, per=2.6, x=0.5):
    """items: (pad, label, url). Rustige overvloei tussen de kaarten, in een bestand."""
    pngs = [png(f"{name}_{i}", kaart(eyebrow, title, p, lab, i + 1, len(items), url), BG) for i, (p, lab, url) in enumerate(items)]
    args = []; fc = ""
    for i, p in enumerate(pngs):
        args += ["-loop", "1", "-t", f"{per + x}", "-framerate", str(FPS), "-i", p]
    prev = "[0:v]"
    for i in range(1, len(pngs)):
        fc += f"{prev}[{i}:v]xfade=transition=fade:duration={x}:offset={i * per}[x{i}];"; prev = f"[x{i}]"
    total = len(pngs) * per + x
    fc += f"{prev}fade=in:st=0:d=0.6:color={BGHEX},fade=out:st={total - 0.5}:d=0.5:color={BGHEX},format=yuv420p"
    run([*args, "-filter_complex", fc], f"{OUT}/s{n}.mp4")

def main(R, logo_mp4, eind=None):
    A, B, C1, C2, BUR = (f"{R}/{x}.mp4" for x in ("A", "B", "C1", "C2", "bureau"))
    build2.overlays(["-i", BUR], f"[0:v]fps={FPS},setpts=PTS-STARTPTS", [(png("t_bureau", titel_bureau), 0.5, 4.6)], 6.0, f"{OUT}/s1.mp4", fades=False)
    run(["-ss", f"{179/FPS}", "-i", A, "-vf", f"fps={FPS},setpts=PTS-STARTPTS,format=yuv420p"], f"{OUT}/a_tail.mp4")
    run(["-i", B, "-vf", f"fps={FPS},trim=end_frame=239,setpts=PTS-STARTPTS,format=yuv420p"], f"{OUT}/b_head.mp4")   # beeld 241-479
    run(["-i", C1, "-vf", f"fps={FPS},format=yuv420p"], f"{OUT}/c1.mp4"); run(["-i", C2, "-vf", f"fps={FPS},format=yuv420p"], f"{OUT}/c2.mp4")
    parts = ["a_tail", "b_head", "c1", "c2"]
    if eind:  # AI-eindbeeld: rustige overvloei + langzame zoom
        run(["-loop", "1", "-t", "5", "-framerate", str(FPS), "-i", eind, "-vf",
             f"scale=1296:1620,zoompan=z='1.0+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=150:s={W}x{H}:fps={FPS},format=yuv420p"], f"{OUT}/eind.mp4")
    open(f"{OUT}/ab.txt", "w").write("".join(f"file '{OUT}/{p}.mp4'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/ab.txt", "-c", "copy", f"{OUT}/ab.mp4"], check=True)
    src = f"{OUT}/ab.mp4"
    if eind:
        d0 = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
        run(["-i", src, "-i", f"{OUT}/eind.mp4", "-filter_complex", f"[0:v][1:v]xfade=transition=fade:duration=1.2:offset={d0-1.2},format=yuv420p"], f"{OUT}/ab2.mp4"); src = f"{OUT}/ab2.mp4"
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    caps = [(png("c1", caption("01", "SCHETS", "Eerst de maten.")), 0.2, 3.6), (png("c2", caption("02", "OPBOUW", "Dan het model in 3D.")), 4.0, 10.2),
            (png("c3", caption("03", "AFWERKING", "Materiaal, licht en omgeving.")), 10.8, 16.4), (png("c4", caption("", "RIDDERSOFT", "Eerst zien, dan bouwen.")), 16.9, dur - 0.3)]
    run(["-i", src] + sum((["-loop", "1", "-t", f"{dur}", "-i", p] for p, _, _ in caps), []) + ["-filter_complex",
        f"[0:v]fps={FPS}[b0];" + "".join(
            f"[{i+1}:v]fps={FPS},format=rgba,fade=in:st={a}:d=0.6:alpha=1,fade=out:st={b-0.6}:d=0.6:alpha=1[c{i}];[b{i}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[b{i+1}];"
            for i, (_, a, b) in enumerate(caps)) + f"[b{len(caps)}]fade=out:st={dur-0.5}:d=0.5:color={BGHEX},format=yuv420p"], f"{OUT}/s2.mp4")
    a = f"{SITE}/src/assets/projects"; c = f"{SITE}/public/img/configurators"
    reeks(3, "web", "WEBSITES", "Websites die\nwij bouwden.", [(f"{a}/presentatiegigant.webp", "presentatiegigant.nl", "presentatiegigant.nl"), (f"{a}/rb-project.webp", "rb-project.nl", "rb-project.nl"),
          (f"{a}/judalevison.webp", "judalevison.nl", "judalevison.nl"), (f"{a}/deurenvanstaal.webp", "deurenvanstaal.com", "deurenvanstaal.com"),
          (f"{a}/talentgerichtleren.webp", "talentgerichtleren.nl", "talentgerichtleren.nl"), (f"{a}/noelenco.webp", "noelenco.nl", "noelenco.nl")])
    reeks(4, "cfg", "3D-CONFIGURATORS", "Uw klant stelt\nzelf samen.", [(f"{c}/dvs-deur.jpg", "Stalen deur", None), (f"{c}/rb-aanbouw.jpg", "Aanbouw", None), (f"{c}/pg-stand.jpg", "Beursstand", None),
          (f"{c}/sp-poort.jpg", "Poort en hekwerk", None), (f"{c}/vistamont-kantoorwand.jpg", "Glazen kantoorwand", None), (f"{c}/jl-kaarsenlamp.jpg", "Kaarsenlamp", None)])
    still(5, 5.0, wie_wij_zijn); still(6, 5.5, beloftes)
    txt = png("logo_txt", s1_text)
    run(["-i", logo_mp4, "-loop", "1", "-t", "6", "-i", txt, "-filter_complex",
         f"[1:v]fps={FPS},format=rgba,fade=in:st=3.4:d=0.9:alpha=1[t];[0:v]fps={FPS},trim=duration=6,setpts=PTS-STARTPTS[v];[v][t]overlay=0:0,fade=in:st=0:d=0.5,fade=out:st=5.5:d=0.5:color={BGHEX},format=yuv420p"], f"{OUT}/s7.mp4")
    still(8, 6.0, slot)
    open(f"{OUT}/list.txt", "w").write("".join(f"file '{OUT}/s{i}.mp4'\n" for i in range(1, 9)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{P}/film3-stil.mp4"], check=True)

if __name__ == "__main__":
    main(*sys.argv[1:])
