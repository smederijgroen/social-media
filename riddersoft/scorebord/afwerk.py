# Tekstlagen (tekst/0000.png..) en klapgeluid (klap.wav) bij de scorebord-reel. Gebruik: afwerk.py <map met kleppen.json> <uitmap>
import sys, os, json, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
G, U = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); S = next(p for p in (H, H+"/scorebord") if os.path.exists(p+"/BricolageGrotesque-600.ttf"))
KOP, TXT = S+"/BricolageGrotesque-600.ttf", S+"/SchibstedGrotesk-500.ttf"; os.makedirs(U+"/tekst", exist_ok=True)
INK = (22, 24, 28); ff = lambda p, s: ImageFont.truetype(p, s)
logo = Image.open(U+"/logo.png").convert("RGBA") if os.path.exists(U+"/logo.png") else None
# begin, eind, [(tekst, letter, maat, y)], logo
T = [(0, 73, [("Hoe vaak toont Google", KOP, 80, 222), ("uw website?", KOP, 80, 308)], 0),
     (80, 207, [("Ons live scorebord", KOP, 92, 285), ("Elke ochtend bijgewerkt", TXT, 48, 366)], 0),
     (238, 321, [("50% vaker dan de 28 dagen ervoor", KOP, 60, 330)], 0),
     (496, 600, [("riddersoft.nl", KOP, 100, 350)], 1)]
z = lambda x: (lambda q: 1-(1-q)**3)(max(0, min(1, x)))
for f in range(600):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    for a, e, R, lg in T:
        if not a <= f < e: continue
        for k, (t, l, m, y) in enumerate(R):
            q = 1 if a == 0 else z((f-a-k*4)/12); uit = 1 if e == 600 else max(0, min(1, (e-f)/6)); L = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(L).text((540, y+(1-q)*26), t, font=ff(l, m), fill=(*INK, int(255*q*uit)), anchor="mm"); im = Image.alpha_composite(im, L)
        if lg and logo: q = z((f-a)/12); lo = logo.copy(); lo.putalpha(lo.getchannel("A").point(lambda v: int(v*q))); im.alpha_composite(lo, (540-lo.width//2, 170))
    im.save(f"{U}/tekst/{f:04d}.png", compress_level=1)
sr = 48000; n = sr*20; a = np.zeros((n+sr, 2)); rng = np.random.default_rng(3); K = json.load(open(G+"/kleppen.json"))
def klik(groot):
    d = int(sr*(.09 if groot else .045)); t = np.arange(d)/sr; r = rng.standard_normal(d); r = np.convolve(r, np.ones(5 if groot else 3)/(5 if groot else 3), "same")
    f0 = rng.uniform(260, 330) if groot else rng.uniform(900, 1500)
    return (r*np.exp(-t*(70 if groot else 170))*.8 + np.sin(2*math.pi*f0*t)*np.exp(-t*(55 if groot else 130))*.5)
for t, i in K["klein"]:
    if t < 598: k = klik(0)*rng.uniform(.10, .2); p = int(t/30*sr); pan = .5+(i-3)*.09; a[p:p+len(k), 0] += k*(1-pan)*1.4; a[p:p+len(k), 1] += k*pan*1.4
for t in K["groot"]: k = klik(1)*.4; p = int(t/30*sr); a[p:p+len(k)] += k[:, None]
a = np.clip(a[:n], -1, 1); w = wave.open(U+"/klap.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a*32767*.7).astype("<i2").tobytes()); w.close()
