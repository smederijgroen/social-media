"""Riddersoft promo 'Zo tekenen wij' 1080x1350, 30 fps. Blender-beelden + titels -> scenes -> concat."""
import subprocess, os, sys
from PIL import Image, ImageDraw
from build import (W, H, FPS, BG, WHITE, STEEL, BLUE, MUTED, P, LOGOS, ENC, BGHEX, WX,
                   font, spaced, spaced_w, s6 as beloftes, s7 as slot, s1_text)

OUT = f"{P}/scenes2"
os.makedirs(OUT, exist_ok=True)


def png(name, fn, bg=None):
    im = Image.new("RGBA", (W, H), (*bg, 255) if bg else (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), im)
    im.save(f"{OUT}/{name}.png")
    return f"{OUT}/{name}.png"


def run(args, out):
    tmp = out.replace(".mp4", ".tmp.mp4")
    if subprocess.run(["ffmpeg", "-v", "error", "-y", *args, *ENC, tmp]).returncode:
        sys.exit(f"ffmpeg faalde: {out}")
    os.replace(tmp, out)


def still(n, dur, fn):
    p = png(f"s{n}", fn, BG)
    run(["-framerate", str(FPS), "-i", p, "-vf",
         f"format=yuv420p,loop=-1:1,trim=duration={dur},fade=in:st=0:d=0.6:color={BGHEX},fade=out:st={dur-0.5}:d=0.5:color={BGHEX}"],
        f"{OUT}/s{n}.mp4")


def band(d, im, y0=930):
    """Donker verloop onderin voor leesbare ondertitels."""
    g = Image.new("L", (1, H - y0))
    for y in range(H - y0):
        g.putpixel((0, y), int(215 * min(1, y / 240)))
    grad = Image.new("RGBA", (W, H - y0), (5, 7, 11, 255))
    grad.putalpha(g.resize((W, H - y0)))
    im.alpha_composite(grad, (0, y0))


def caption(num, eyebrow, title):
    def fn(d, im):
        band(d, im)
        d.rectangle([WX, 1126, WX + 6, 1156], fill=BLUE)
        spaced(d, (WX + 24, 1126), f"{num}  {eyebrow}" if num else eyebrow, font("inter-500", 26), (200, 212, 226), 4)
        d.text((WX, 1172), title, font=font("space-grotesk-500", 62), fill=WHITE)
    return fn


def overlays(base_inputs, base_chain, caps, dur, out, fades=True):
    """caps: lijst (png, start, eind). Elke titel komt rustig op en gaat rustig weg."""
    args = list(base_inputs)
    fc = base_chain + "[b0];"
    for i, (p, a, b) in enumerate(caps):
        args += ["-loop", "1", "-t", f"{dur}", "-i", p]
        idx = len(base_inputs) // 2 + i
        fc += (f"[{idx}:v]fps={FPS},format=rgba,fade=in:st={a}:d=0.6:alpha=1,fade=out:st={b-0.6}:d=0.6:alpha=1[c{i}];"
               f"[b{i}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[b{i+1}];")
    tail = f"[b{len(caps)}]"
    tail += (f"fade=in:st=0:d=0.5:color={BGHEX},fade=out:st={dur-0.5}:d=0.5:color={BGHEX}," if fades else "") + "format=yuv420p"
    run([*args, "-filter_complex", fc + tail], out)


def titel_bureau(d, im):
    d.rectangle([WX, 96, WX + 6, 126], fill=BLUE)
    spaced(d, (WX + 24, 96), "RIDDERSOFT  3D-TEKENWERK", font("inter-500", 26), (200, 212, 226), 4)
    d.text((WX, 144), "Zo tekenen wij.", font=font("space-grotesk-500", 92), fill=WHITE)


def wat_wij_maken(d, im):
    d.rectangle([WX, 232, WX + 6, 262], fill=BLUE)
    spaced(d, (WX + 24, 232), "WAT WIJ MAKEN", font("inter-500", 26), STEEL, 4)
    d.multiline_text((WX, 286), "Van tekening\ntot werkende\nsoftware.", font=font("space-grotesk-500", 84), fill=WHITE, spacing=10)
    y = 690
    for t in ["Websites met eigen beheer", "Webapps en offerte-apps", "3D-configurators", "3D-tekenwerk en renders"]:
        d.line([WX, y - 24, W - WX, y - 24], fill=(40, 48, 60), width=1)
        d.rectangle([WX, y + 14, WX + 14, y + 28], fill=BLUE)
        d.text((WX + 44, y - 8), t, font=font("space-grotesk-500", 48), fill=WHITE)
        y += 116
    d.line([WX, y - 24, W - WX, y - 24], fill=(40, 48, 60), width=1)
    spaced(d, (WX, H - 96), "RIDDERSOFT.NL", font("inter-500", 24), (86, 98, 114), 6)


def wie_wij_zijn(d, im):
    d.rectangle([WX, 430, WX + 6, 460], fill=BLUE)
    spaced(d, (WX + 24, 430), "WIE WIJ ZIJN", font("inter-500", 26), STEEL, 4)
    d.multiline_text((WX, 500), "Wij komen\nzelf uit de\ntechniek.", font=font("space-grotesk-500", 104), fill=WHITE, spacing=14)
    d.multiline_text((WX, 890), "De nieuwste technieken.\nEn iemand die met u meedenkt.", font=font("inter-400", 40), fill=MUTED, spacing=16)


def main(R, logo_mp4):
    A, B, BUR = f"{R}/A.mp4", f"{R}/B.mp4", f"{R}/bureau.mp4"
    # S1: bureau met beeldscherm, rustig inzoomen
    overlays(["-i", BUR], f"[0:v]fps={FPS},setpts=PTS-STARTPTS", [(png("t_bureau", titel_bureau), 0.5, 4.6)], 6.0, f"{OUT}/s1.mp4", fades=False)
    # S2: doorlopend shot: plattegrond (vanaf beeld 180) + opbouw
    run(["-ss", f"{179/FPS}", "-i", A, "-vf", f"fps={FPS},setpts=PTS-STARTPTS,format=yuv420p"], f"{OUT}/a_tail.mp4")
    run(["-i", B, "-vf", f"fps={FPS},format=yuv420p"], f"{OUT}/b_full.mp4")
    lst = f"{OUT}/ab.txt"
    open(lst, "w").write(f"file '{OUT}/a_tail.mp4'\nfile '{OUT}/b_full.mp4'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{OUT}/ab.mp4"], check=True)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/ab.mp4"]))
    caps = [(png("c1", caption("01", "SCHETS", "Eerst de maten.")), 0.2, 3.6),
            (png("c2", caption("02", "OPBOUW", "Dan het model in 3D.")), 4.0, 10.2),
            (png("c3", caption("03", "AFWERKING", "Materiaal, licht en omgeving.")), 10.8, 16.4),
            (png("c4", caption("", "RIDDERSOFT", "Eerst zien, dan bouwen.")), 16.9, dur - 0.3)]
    run(["-i", f"{OUT}/ab.mp4"] + sum((["-loop", "1", "-t", f"{dur}", "-i", p] for p, _, _ in caps), []) + ["-filter_complex",
        f"[0:v]fps={FPS}[b0];" + "".join(
            f"[{i+1}:v]fps={FPS},format=rgba,fade=in:st={a}:d=0.6:alpha=1,fade=out:st={b-0.6}:d=0.6:alpha=1[c{i}];"
            f"[b{i}][c{i}]overlay=0:0:enable='between(t,{a},{b})'[b{i+1}];" for i, (_, a, b) in enumerate(caps))
        + f"[b{len(caps)}]fade=out:st={dur-0.5}:d=0.5:color={BGHEX},format=yuv420p"], f"{OUT}/s2.mp4")
    still(3, 5.5, wat_wij_maken)
    still(4, 5.0, wie_wij_zijn)
    still(5, 5.5, beloftes)
    # S6: logo
    txt = png("logo_txt", s1_text)
    run(["-i", logo_mp4, "-loop", "1", "-t", "6", "-i", txt, "-filter_complex",
         f"[1:v]fps={FPS},format=rgba,fade=in:st=3.4:d=0.9:alpha=1[t];[0:v]fps={FPS},trim=duration=6,setpts=PTS-STARTPTS[v];"
         f"[v][t]overlay=0:0,fade=in:st=0:d=0.5,fade=out:st=5.5:d=0.5:color={BGHEX},format=yuv420p"], f"{OUT}/s6.mp4")
    still(7, 6.0, slot)
    lst = f"{OUT}/list.txt"
    open(lst, "w").write("".join(f"file '{OUT}/s{i}.mp4'\n" for i in range(1, 8)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{P}/film2-stil.mp4"], check=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
