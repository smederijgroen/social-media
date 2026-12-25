# Bouwt DVS-reels van projectfoto's: zachte overgangen, tekst die in- en uitveegt,
# logo-animatie met slogan en een fade-out van beeld en muziek.
import cv2, numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONTS = os.environ.get('DVS_FONTS', '/home/claude/werk/reel/ttf')
CREAM = (247, 245, 241); INK = (24, 22, 20); BRONS = (176, 141, 87)
F = lambda n, s: ImageFont.truetype(f'{FONTS}/{n}.ttf', s)
ease = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))


def track(d, xy, txt, font, fill, sp):
    x, y = xy
    for c in txt:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + sp


def cap_layer(c):
    """RGBA-laag met tekst. stijl 'serif' (Instagram) of 'sans' (TikTok)."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if c.get('stijl') == 'sans':
        f = F('inter-700', c.get('size', 82)); lines = c['regels']; y = c.get('y', 250)
        for l in lines:
            w = d.textlength(l, font=f); b = 22; h = int(f.size * 1.24)
            d.rounded_rectangle((70, y, 70 + w + 2 * b, y + h), 0, fill=(*CREAM, 240))
            d.text((70 + b, y + h / 2), l, font=f, fill=(*INK, 255), anchor='lm'); y += h + 8
    else:
        y = c.get('y', 1290)
        if c.get('kicker'):
            track(d, (84, y), c['kicker'].upper(), F('inter-500', 27), (*CREAM, 235), 5)
            d.line((84, y + 52, 84 + 90, y + 52), fill=(*BRONS, 255), width=3)
        f1, f2 = F('serif-500', c.get('size', 104)), F('serif-500i', c.get('size', 104))
        y += 74
        for k, l in enumerate(c['regels']):
            d.text((80, y), l, font=f1 if k == 0 else f2, fill=(255, 253, 249, 255)); y += int(f1.size * 1.0)
    o = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)
    if c.get('stijl') == 'sans': return o
    a = o[..., 3].astype(np.float32) / 255; sh = np.clip(cv2.GaussianBlur(a, (0, 0), 16) * 1.5, 0, .72)   # zachte schaduw voor leesbaarheid
    A = a + sh * (1 - a); o[..., :3] = (o[..., :3] * (a / np.maximum(A, 1e-4))[..., None]).astype(np.uint8); o[..., 3] = (A * 255).astype(np.uint8)
    return o


def grad(serif):
    g = np.zeros((H, W), np.float32)
    if serif:
        y = np.linspace(0, 1, H); g[:] = (np.clip((y - .58) / .34, 0, 1) ** 1.1 * .5)[:, None]
    return g


def blend(base, layer, alpha):
    ys = np.where(alpha.max(1) > 0)[0]
    if len(ys) == 0: return base
    a, b = ys[0], ys[-1] + 1
    A = alpha[a:b, :, None]
    base[a:b] = (base[a:b] * (1 - A) + layer[a:b, :, :3] * A).astype(np.uint8)
    return base


def wipe(t, t0, t1, first=False, tin=.55, tout=.6):
    """Masker over de breedte: tekst veegt van links naar rechts in en weer uit."""
    x = np.linspace(0, 1, W, dtype=np.float32); s = .35
    p = 1 if first else ease((t - t0) / tin); q = ease((t - (t1 - tout)) / tout)
    return np.clip((p * (1 + s) - x) / s, 0, 1) * (1 - np.clip((q * (1 + s) - x) / s, 0, 1))


def frame_of(img, rect):
    cx, cy, w = rect; s = W / w
    M = np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if s < .6 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def fit(img, rect):
    h, w = img.shape[:2]; cx, cy, rw = rect
    rw = min(rw, w, h * W / H); rh = rw * H / W
    return (min(max(cx, rw / 2), w - rw / 2), min(max(cy, rh / 2), h - rh / 2), rw)


def build(out, scenes, caps, logo_at, slogan_at, dur, voice=None, voice_at=.45, music_at=16.35, music_vol=.17, fade_mus=4.2, xf=.8, serif=True):
    imgs = {}
    for s in scenes:
        if s['src'].endswith(('.mp4', '.mov')):
            cap = cv2.VideoCapture(s['src']); fr = []
            while True:
                ok, f = cap.read()
                if not ok: break
                fr.append(f)
            s['frames'] = fr
        elif s['src'] not in imgs:
            a = cv2.imread(s['src']); assert a is not None, s['src']
            # eenmaal voorverkleinen voorkomt flikkeren bij zoomen
            k = min(1, 1500 / a.shape[1]); imgs[s['src']] = (a if k == 1 else cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA), k)
    logo = []; cap = cv2.VideoCapture(f'{REPO}/logos/dvs-logo-animatie.mp4'); lf = cap.get(5) or 30
    while True:
        ok, f = cap.read()
        if not ok: break
        logo.append(f)
    bg = tuple(int(v) for v in np.median(logo[0].reshape(-1, 3), 0))
    layers = [cap_layer(c) for c in caps]; G = grad(serif)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((W / 2, 1440), 'Op maat gemaakt,', font=F('serif-500', 84), fill=(*INK, 255), anchor='mm')
    d.text((W / 2, 1528), 'voor jouw huis.', font=F('serif-500i', 84), fill=(*INK, 255), anchor='mm')
    d.line((W / 2 - 45, 1612, W / 2 + 45, 1612), fill=(*BRONS, 255), width=3)
    d.text((W / 2, 1664), 'deurenvanstaal.com', font=F('inter-500', 40), fill=(*INK, 255), anchor='mm')
    slog = cv2.cvtColor(np.array(im), cv2.COLOR_RGBA2BGRA)

    def scene(i, t):
        s = scenes[i]; p = ease_lin((t - s['t0'] + xf / 2) / (s['t1'] - s['t0'] + xf))
        if 'frames' in s:
            k = int(min(len(s['frames']) - 1, max(0, s.get('from', 0) * 30 + (t - s['t0'] + xf / 2) * 30 * s.get('speed', 1)))); img, kk = s['frames'][k], 1
        else: img, kk = imgs[s['src']]
        a = fit(img, [v * kk for v in s['a']]); b = fit(img, [v * kk for v in s['b']])
        return frame_of(img, fit(img, [a[j] + (b[j] - a[j]) * p for j in range(3)]))

    ease_lin = lambda x: (lambda v: v * .55 + ease(v) * .45)(min(1, max(0, x)))
    N = int(dur * FPS); tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', tmp], stdin=subprocess.PIPE)
    first = None
    for n in range(N):
        t = n / FPS; f = None
        if t < logo_at + 1.0:
            i = max(j for j, s in enumerate(scenes) if t >= s['t0'] - xf / 2 or j == 0)
            f = scene(i, t)
            if i > 0 and t < scenes[i]['t0'] + xf / 2:
                w = ease((t - scenes[i]['t0'] + xf / 2) / xf); f = cv2.addWeighted(scene(i - 1, t), 1 - w, f, w, 0)
            tot = np.zeros(1)
            act = [(c, l) for c, l in zip(caps, layers) if c['t0'] <= t < c['t1']]
            if serif: f = blend(f, np.zeros((H, W, 3), np.uint8), G * (1 - ease((t - logo_at + .2) / .8)))
            for c, l in act:
                m = wipe(t, c['t0'], c['t1'], first=c['t0'] == 0); f = blend(f, l, (l[..., 3].astype(np.float32) / 255) * m[None])
        if t >= logo_at:
            k = min(len(logo) - 1, int((t - logo_at - .25) * lf * 1.15)) if t > logo_at + .25 else 0
            L = cv2.resize(logo[max(0, k)], (W, H)) if logo[0].shape[1] != W else logo[max(0, k)].copy()
            q = ease((t - slogan_at) / .7) if t > slogan_at else 0
            if q: L = blend(L, slog, (slog[..., 3].astype(np.float32) / 255) * np.clip((q * 1.35 - np.linspace(0, 1, W, dtype=np.float32)) / .35, 0, 1)[None])
            w = ease((t - logo_at) / 1.0); f = L if f is None or w >= 1 else cv2.addWeighted(f, 1 - w, L, w, 0)
            z = ease((t - (dur - 1.1)) / 1.0)
            if z: f = cv2.addWeighted(f, 1 - z, np.full_like(f, bg), z, 0)
        if first is None: first = f.copy()
        p.stdin.write(np.ascontiguousarray(f).tobytes())
    p.stdin.close(); p.wait()
    cv2.imwrite(out.replace('.mp4', '-omslag.jpg'), first, [1, 94])
    mus = f"[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume={music_vol},afade=t=in:d=0.4"
    if voice:
        e = logo_at
        mus = f"[1:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume='{music_vol}+{music_vol}*1.1*clip((t-{dur - 4.2:.2f})/1.2,0,1)':eval=frame,afade=t=in:d=0.4"
        flt = mus + f",afade=t=out:st={dur - fade_mus:.2f}:d={fade_mus - .1:.2f}:curve=tri[m];[2:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,adelay={int(voice_at * 1000)}:all=1,apad[v];[m][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.86[a]"
    else:
        flt = mus + f",afade=t=out:st={dur - fade_mus:.2f}:d={fade_mus - .1:.2f}:curve=tri,alimiter=limit=0.86[a]"
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-ss', str(music_at), '-i', f'{REPO}/music/track.mp3'] + (['-i', voice] if voice else []) + ['-filter_complex', flt, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(dur), '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True); os.remove(tmp); print(out, dur)
