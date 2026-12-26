"""Smederij-reel "Staal van de week: grepen voor je keuken" (9 januari 2027). Alleen echte projectfoto's, vaste muziek, geen stem.
Gebruik: DVS_FONTS=<map met ttf> python3 smederij/reels/keukengrepen.py   (letters: zie dvs/reels/reel_engine.py)
Vooraf: omslag met tools/raster.py naar output/smederij-keukengrepen-reel-omslag.jpg"""
import sys, os, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); sys.path.insert(0, R + '/dvs/reels')
from reel_engine import cap_layer, grad, blend, wipe, frame_of, fit, ease, F, W, H, FPS
P = R + '/stills/projecten/od-keukengrepen-'; OUT = R + '/output/smederij-keukengrepen-reel.mp4'
RUST = (122, 59, 34); KOPER = (232, 178, 122); XF = .6; DUR = 19.6; EIND = 15.4

def modellen():
    im = Image.new('RGB', (W, H), RUST); y = 250
    for n, box in (('07', None), ('08', None)):
        a = Image.open(f'{P}{n}.jpg').convert('RGB'); a = a.resize((912, int(a.height * 912 / a.width)), Image.LANCZOS)
        im.paste(a, (84, y)); ImageDraw.Draw(im).rectangle((74, y - 10, 1005, y + a.height + 9), outline=KOPER, width=2); y += a.height + 74
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def eind():
    im = Image.new('RGB', (W, H), RUST); d = ImageDraw.Draw(im); l = Image.open(R + '/logos/smederij-logo-transparant-wit.png').convert('RGBA')
    l = l.crop(l.getbbox()); l = l.resize((560, int(l.height * 560 / l.width)), Image.LANCZOS); im.paste(l, ((W - 560) // 2, 700), l); y = 700 + l.height + 120
    d.text((W / 2, y), 'Op maat gemaakt', font=F('serif-500', 80), fill='white', anchor='mm'); d.text((W / 2, y + 92), 'in Papendrecht.', font=F('serif-500i', 80), fill='white', anchor='mm')
    d.line((W / 2 - 45, y + 172, W / 2 + 45, y + 172), fill=KOPER, width=3); d.text((W / 2, y + 226), 'smederijpapendrecht.nl', font=F('inter-500', 40), fill='white', anchor='mm')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

I = {n: cv2.imread(P + n + '.jpg') for n in ('02', '04', 'houten-03', 'grijs-eiland-04', 'grijs-eiland-05')}
I['omslag'] = cv2.imread(R + '/output/smederij-keukengrepen-reel-omslag.jpg'); I['modellen'] = modellen(); I['eind'] = eind()
V = (540, 960, 1080)
# beeld, begin, uitsnede begin (midden x, midden y, breedte) en eind
S = [('omslag', 0, V, V), ('02', 1.7, (470, 800, 900), (430, 800, 820)), ('houten-03', 4.4, (560, 800, 900), (640, 860, 780)), ('grijs-eiland-04', 7.0, (610, 800, 900), (640, 820, 820)),
     ('04', 9.5, (560, 800, 900), (600, 820, 800)), ('modellen', 12.0, V, (540, 940, 1040)), ('eind', EIND, V, V)]
C = [dict(t0=2.0, t1=4.3, kicker='Hoge kast', regels=['Lange grepen,', 'op lengte gemaakt.'], size=92), dict(t0=4.7, t1=6.9, kicker='Laden', regels=['Dezelfde greep', 'op de laden.'], size=92), dict(t0=7.3, t1=9.4, kicker='Kookeiland', regels=['Een stang', 'met haken.'], size=92),
     dict(t0=9.8, t1=11.9, kicker='Detail', regels=['Zelfde staal,', 'ook in het klein.'], size=92), dict(t0=12.3, t1=15.2, regels=['Zwart of roestlook:', 'wat kies jij?'], size=92, y=1230)]
L = [cap_layer(c) for c in C]; G = grad(True); TMP = OUT + '.tmp.mp4'
def beeld(i, t):
    n, t0, a, b = S[i]; t1 = S[i + 1][1] if i + 1 < len(S) else DUR; p = min(1, max(0, (t - t0 + XF / 2) / (t1 - t0 + XF))); img = I[n]
    if n in ('eind', 'omslag'): return img.copy()
    a, b = fit(img, a), fit(img, b); return frame_of(img, fit(img, [a[j] + (b[j] - a[j]) * p for j in range(3)]))
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', TMP], stdin=subprocess.PIPE)
for k in range(int(DUR * FPS)):
    t = k / FPS; i = max(j for j, s in enumerate(S) if j == 0 or t >= s[1] - XF / 2); f = beeld(i, t)
    v = 0 if S[i][0] in ('omslag', 'eind', 'modellen') else 1
    if v: f = blend(f, np.zeros((H, W, 3), np.uint8), G)
    if i and t < S[i][1] + XF / 2:
        w = ease((t - S[i][1] + XF / 2) / XF); g = beeld(i - 1, t)
        if S[i - 1][0] not in ('omslag', 'eind', 'modellen'): g = blend(g, np.zeros((H, W, 3), np.uint8), G)
        f = cv2.addWeighted(g, 1 - w, f, w, 0)
    for c, l in zip(C, L):
        if c['t0'] <= t < c['t1']: f = blend(f, l, l[..., 3].astype(np.float32) / 255 * wipe(t, c['t0'], c['t1'])[None])
    z = ease((t - (DUR - 1.1)) / 1.0)
    if z: f = cv2.addWeighted(f, 1 - z, np.full_like(f, RUST[::-1]), z, 0)   # wegvagen naar de merkkleur, niet naar zwart
    pr.stdin.write(np.ascontiguousarray(f).tobytes())
pr.stdin.close(); pr.wait()
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP, '-ss', '16.35', '-i', R + '/music/track.mp3', '-filter_complex', f'[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume=.8,afade=t=in:d=0.3,afade=t=out:st={DUR - 4}:d=3.9:curve=tri,alimiter=limit=0.86[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', OUT], check=True); os.remove(TMP); print(OUT)
