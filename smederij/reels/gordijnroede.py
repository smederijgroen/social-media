"""Foto-reel gordijnroedes, 23 januari 2027 (Smederij Papendrecht). Zelfde opzet als januari_2027.py: echte projectfoto's, vaste muziek, geen stem.
Gebruik: DVS_FONTS=<map met ttf> python3 smederij/reels/gordijnroede.py gordijnroede [still]"""
import sys, os, subprocess, cv2, numpy as np
from PIL import Image, ImageDraw
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); sys.path.insert(0, R + '/dvs/reels')
from reel_engine import cap_layer, grad, blend, wipe, frame_of, fit, ease, F, W, H, FPS
P = R + '/stills/projecten/'; XF = .6
M = {'smederij': dict(bg=(122, 59, 34), acc=(232, 178, 122), slog=('Op maat gemaakt', 'in Papendrecht.'), site='smederijpapendrecht.nl'),
     'dvs': dict(bg=(42, 33, 28), acc=(195, 154, 74), slog=('Op maat gemaakt,', 'voor jouw huis.'), site='deurenvanstaal.com')}

def eind(m, merk):
    im = Image.new('RGB', (W, H), m['bg']); d = ImageDraw.Draw(im); l = Image.open(f'{R}/logos/{merk}-logo-transparant-wit.png').convert('RGBA')
    l = l.crop(l.getbbox()); b = 560 if merk == 'smederij' else 480; l = l.resize((b, int(l.height * b / l.width)), Image.LANCZOS); im.paste(l, ((W - b) // 2, 660), l); y = 660 + l.height + 120
    d.text((W / 2, y), m['slog'][0], font=F('serif-500', 80), fill='white', anchor='mm'); d.text((W / 2, y + 92), m['slog'][1], font=F('serif-500i', 80), fill='white', anchor='mm')
    d.line((W / 2 - 45, y + 172, W / 2 + 45, y + 172), fill=m['acc'], width=3); d.text((W / 2, y + 226), m['site'], font=F('inter-500', 40), fill='white', anchor='mm')
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

def kaart(m, foto, y=420):
    """Liggende foto op volle breedte in een lijst, zodat hij scherp blijft en het product compleet is."""
    im = Image.new('RGB', (W, H), m['bg']); a = Image.open(foto).convert('RGB'); a = a.resize((912, round(a.height * 912 / a.width)), Image.LANCZOS)
    y = min(y, 1240 - a.height); im.paste(a, (84, y)); ImageDraw.Draw(im).rectangle((74, y - 10, 1005, y + a.height + 9), outline=m['acc'], width=2)
    return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)

# beeld ('k:' = in een lijst), begin, uitsnede begin en eind (midden x, midden y, breedte), kicker, tekst
J = {
 'gordijnroede': ('smederij', 'smederij-gordijnroede-reel', [
   ('k:od-gordijnroedes-01-uitsnede', 1.7, None, None, 'Het eindstuk', ['Eerst heet,', 'dan de hamer.']), ('k:od-gordijnroedes-02-uitsnede', 4.7, None, None, 'De houder', ['Een ring', 'om de roede.']),
   ('k:od-gordijnroedes-03-uitsnede', 7.7, None, None, 'De kleur', ['In zwart', 'of in roestlook.']), ('k:od-gordijnroedes-03', 10.7, None, None, None, ['Op maat', 'voor jouw raam.'])], 13.8)}

def maak(naam, still=False):
    merk, id_, beelden, EIND = J[naam]; m = M[merk]; DUR = EIND + 4.2; OUT = f'{R}/output/{id_}.mp4'; V = (540, 960, 1080)
    S = [('omslag', 0, V, V)] + [b[:4] for b in beelden] + [('eind', EIND, V, V)]; I = {'omslag': cv2.imread(f'{R}/output/{id_}-omslag.jpg'), 'eind': eind(m, merk)}
    for n, *_ in S[1:-1]: I[n] = kaart(m, P + n[2:] + '.jpg') if n[:2] == 'k:' else cv2.imread(P + n + '.jpg')
    C = []
    for k, b in enumerate(beelden):
        t1 = S[k + 2][1]; c = dict(t0=b[1] + .3, t1=t1 - .05, regels=b[5], size=96)
        if b[4]: c['kicker'] = b[4]
        C.append(c)
    L = [cap_layer(c) for c in C]; G = grad(True); Z = np.zeros((H, W, 3), np.uint8); vlak = lambda n: n in ('omslag', 'eind') or n[:2] == 'k:'
    def beeld(i, t):
        n, t0, a, b = S[i]; img = I[n]
        if n in ('omslag', 'eind'): return img.copy()
        t1 = S[i + 1][1]; p = min(1, max(0, (t - t0 + XF / 2) / (t1 - t0 + XF)))
        if a is None: a, b = V, (540, 900, 1010)
        a, b = fit(img, a), fit(img, b); f = frame_of(img, fit(img, [a[j] + (b[j] - a[j]) * p for j in range(3)]))
        return f if vlak(n) else blend(f, Z, G)
    def frame(t):
        i = max(j for j, s in enumerate(S) if j == 0 or t >= s[1] - XF / 2); f = beeld(i, t)
        if i and t < S[i][1] + XF / 2: w = ease((t - S[i][1] + XF / 2) / XF); f = cv2.addWeighted(beeld(i - 1, t), 1 - w, f, w, 0)
        for c, l in zip(C, L):
            if c['t0'] <= t < c['t1']: f = blend(f, l, l[..., 3].astype(np.float32) / 255 * wipe(t, c['t0'], c['t1'])[None])
        z = ease((t - (DUR - 1.1)) / 1.0)
        return cv2.addWeighted(f, 1 - z, np.full_like(f, m['bg'][::-1]), z, 0) if z else f
    if still:
        ts = [0] + [(s[1] + S[j + 2][1]) / 2 for j, s in enumerate(S[1:-1])] + [EIND + 1.5]
        cv2.imwrite(f'/tmp/w/{naam}.jpg', np.hstack([cv2.resize(frame(t), (360, 640), interpolation=cv2.INTER_AREA) for t in ts])); return
    TMP = OUT + '.tmp.mp4'
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', TMP], stdin=subprocess.PIPE)
    for k in range(int(DUR * FPS)): pr.stdin.write(np.ascontiguousarray(frame(k / FPS)).tobytes())
    pr.stdin.close(); pr.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', TMP, '-ss', '16.35', '-i', R + '/music/track.mp3', '-filter_complex', f'[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume=.8,afade=t=in:d=0.3,afade=t=out:st={DUR - 4}:d=3.9:curve=tri,alimiter=limit=0.86[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(DUR), '-movflags', '+faststart', OUT], check=True); os.remove(TMP); print(OUT, DUR)
maak(sys.argv[1], len(sys.argv) > 2)
