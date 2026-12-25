"""Vast Instagram-raster voor Deuren van Staal en Smederij Papendrecht (wens Laurens, 26 december 2026).

Elke dag een vaste rubriek en een vaste vorm. De vormen herhalen per drie, dus elke kolom in het raster krijgt een eigen stijl:
  foto   volle foto met smalle merkbalk     ma en do
  licht  lichte kaart met foto en titel     di en vr
  kleur  kaart in merkkleur, ook reels      wo en za

Gebruik:
  python3 tools/raster.py tegel <dvs|smederij> <foto|licht|kleur> "<rubriek>" "<titel>" <foto.jpg> <uit.jpg> [positie] [1920]
  python3 tools/raster.py hoogtepunten
  python3 tools/raster.py voorbeeld
"""
import sys, base64, pathlib, html
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent.parent
F = pathlib.Path('/tmp/fonts/node_modules/@fontsource')
M = {'dvs': dict(bg='#2A211C', acc='#C39A4A', licht='#F4F1EB', ink='#2A211C', site='deurenvanstaal.com', naam='deurenvanstaal', lh=120),
     'smederij': dict(bg='#7A3B22', acc='#E8B27A', licht='#F5F0E9', ink='#4A2415', site='smederijpapendrecht.nl', naam='smederijpapendrecht', lh=112)}

def b64(p, t='image/jpeg'):
    return f'data:{t};base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()

def fonts():
    f = lambda n, w, p, s='normal': f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url({b64(F/p/'files'/f'{p}-latin-{w}-{s}.woff2','font/woff2')})}}"
    return f('Playfair Display', 500, 'playfair-display') + f('Inter', 400, 'inter') + f('Inter', 500, 'inter')

def logo(merk, kleur):
    return b64(R/f'logos/{merk}-logo-transparant-{kleur}.png', 'image/png')

def tegel(merk, vorm, rubriek, titel, foto, pos='center', h=1350):
    m = M[merk]; e = html.escape; img = b64(foto)
    top = (h - 1350)//2 if h > 1350 else 0
    if vorm == 'foto':
        body = f'''<style>body{{background:#000}}.f{{position:absolute;inset:0 0 {top+206}px 0;background:url({img}) {pos}/cover}}
        .b{{position:absolute;left:0;right:0;bottom:0;height:{top+206}px;background:{m["bg"]};color:#fff;padding:32px 64px;display:flex;justify-content:space-between;gap:30px}}
        h1{{font-size:58px;margin-top:10px}}.b img{{height:{m["lh"]+14}px;align-self:flex-start}}</style>
        <div class=f></div><div class=b><div><div class=l>{e(rubriek)}</div><h1>{e(titel)}</h1></div><img src="{logo(merk,"wit")}"></div>'''
    else:
        licht = vorm == 'licht'
        bg, ink = (m['licht'], m['ink']) if licht else (m['bg'], '#fff')
        lab = ('#8A6A2C' if merk == 'dvs' else '#9A4E2C') if licht else m['acc']
        body = f'''<style>body{{background:{bg};color:{ink}}}.z{{position:absolute;left:84px;right:84px;top:{top+60}px;height:1230px;display:flex;flex-direction:column}}
        .t{{display:flex;justify-content:space-between;align-items:center}}.t img{{height:{m["lh"]}px}}.l{{color:{lab}}}
        .m{{flex:1;margin:34px 0 36px;background:url({img}) {pos}/cover;outline:2px solid {lab};outline-offset:10px}}h1{{font-size:68px}}.s{{font:400 27px Inter;margin-top:16px;opacity:.8}}</style>
        <div class=z><div class=t><div class=l>{e(rubriek)}</div><img src="{logo(merk,"zwart" if licht else "wit")}"></div><div class=m></div><h1>{e(titel)}</h1><div class=s>{m["site"]}</div></div>'''
    return f'''<!doctype html><meta charset=utf-8><style>{fonts()}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:{h}px;overflow:hidden;position:relative}}
    h1{{font-family:'Playfair Display';font-weight:500;line-height:1.1}}.l{{font:500 35px Inter;color:{m["acc"]}}}</style>{body}'''

# Eenvoudige lijntekeningen, vak van 100 x 100
IC = {
 'Projecten': '<path d="M18 48 50 22 82 48V82H18Z"/><path d="M40 82V56H60V82"/>',
 'Schuifdeuren': '<path d="M12 20H88"/><rect x="18" y="26" width="32" height="56"/><rect x="50" y="26" width="32" height="56"/><path d="M18 45H82M18 64H82M44 50V60M56 50V60"/>',
 'Taatsdeuren': '<path d="M24 16V84H76V16Z"/><path d="M34 24 62 16V84L34 76Z"/><path d="M34 42 62 38M34 58 62 61"/>',
 'Balustrades': '<path d="M12 30H88M12 78H88"/><path d="M18 30V78M34 30V78M50 30V78M66 30V78M82 30V78"/>',
 'In 3D': '<path d="M50 14 82 32V68L50 86 18 68V32Z"/><path d="M18 32 50 50 82 32M50 50V86"/>',
 'Werkwijze': '<path d="M16 66H84V82H16Z"/><path d="M28 66V74M40 66V71M52 66V74M64 66V71M76 66V74"/><path d="M28 52 64 16 74 26 38 62 26 64Z"/>',
 'Hekwerken': '<path d="M14 38H86M14 70H86"/><path d="M20 84V28L25 20 30 28V84M45 84V28L50 20 55 28V84M70 84V28L75 20 80 28V84"/>',
 'Poorten': '<path d="M16 84V44Q50 8 84 44V84Z"/><path d="M50 27V84M33 34V84M67 34V84M16 62H84"/>',
 'Trappen': '<path d="M14 84V70H32V56H50V42H68V28H86"/><path d="M14 52 68 10H86M32 56V38M50 42V24M68 28V10"/>',
 'Smeedwerk': '<path d="M50 84V40Q50 16 32 16 18 16 18 30 18 40 28 40 36 40 36 32"/><path d="M50 40Q50 16 68 16 82 16 82 30 82 40 72 40 64 40 64 32"/><path d="M34 84H66"/>',
}
HP = {'dvs': ['Projecten', 'Schuifdeuren', 'Taatsdeuren', 'Balustrades', 'In 3D', 'Werkwijze'],
      'smederij': ['Hekwerken', 'Poorten', 'Trappen', 'Balustrades', 'Smeedwerk', 'In 3D']}

def icoon(naam, kleur, maat):
    return f'<svg viewBox="0 0 100 100" width={maat} height={maat} fill=none stroke="{kleur}" stroke-width=3 stroke-linejoin=round stroke-linecap=round>{IC[naam]}</svg>'

def hoogtepunt(merk, naam):
    m = M[merk]
    return f'<!doctype html><meta charset=utf-8><style>*{{margin:0}}body{{width:1080px;height:1920px;background:{m["bg"]};display:flex;align-items:center;justify-content:center}}</style>{icoon(naam, m["acc"], 430)}'

def schiet(items):
    with sync_playwright() as p:
        b = p.chromium.launch()
        for h, uit, w, hh in items:
            g = b.new_page(viewport={'width': w, 'height': hh}); g.set_content(h); g.evaluate('document.fonts.ready'); g.wait_for_timeout(120)
            g.screenshot(path=str(uit), type='jpeg', quality=92); g.close()
        b.close()

RUB = {'dvs': ['Project van de week', 'In detail', 'In 3D', 'Op locatie', 'Kies maar', 'Binnenkijken'],
       'smederij': ['Project van de week', 'In detail', 'In 3D', 'Op locatie', 'Kies maar', 'Staal van de week']}
P = 'stills/projecten/'
VB = {'dvs': [('Dubbele taatsdeur, Dordrecht', P+'dordrecht-dubbele-taatsdeur-9004-01.jpg', 'center'), ('Zo loopt een boog door', P+'leidschendam-05.jpg', 'center'), ('Schuifdeur met bogen', 'stills/3d/dvs-schuifdeur-deventer.jpg', '30% 50%'),
              ('Schuifdeur, Gouda', 'dvs/reels/beeld/gouda-staand.jpg', '50% 45%'), ('Rookglas of helder?', P+'haarlem-01.jpg', '50% 45%'), ('Eén hal, twee keer staal', 'dvs/reels/beeld/hal-staand.jpg', '50% 40%'),
              ('Deur met boog', P+'leidschendam-02.jpg', 'center'), ('Trap afsluiten met glas', 'dvs/reels/beeld/pap-rechts.jpg', 'center'), ('Zijlicht met ruiten', 'stills/3d/dvs-zijlicht-ruiten.jpg', '45% 50%')],
      'smederij': [('Tuinpoort met boog', P+'hek-boogpoort-melkglas-01.jpg', 'center'), ('Spijlen langs de trap', P+'od-binnenbalustrade-trap-01.jpg', 'center'), ('Trapleuning op maat', 'stills/3d/smederij-trapleuning-krullen.jpg', '60% 50%'),
                   ('Frans balkon met kruis', P+'hek-frans-balkon-01.jpg', 'center'), ('Recht of schuin?', P+'hek-spijlenpoort-01.jpg', 'center'), ('Spiegel met boog', P+'od-boogspiegel-01.jpg', 'center'),
                   ('Hek met poortje', P+'hek-sierhek-voortuin-01.jpg', '45% 50%'), ('Leuning met krul', P+'od-trapleuning-krul-01.jpg', 'center'), ('Balustrade langs de vide', 'stills/3d/smederij-vide-spijlen.jpg', '30% 50%')]}

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'tegel':
        _, _, merk, vorm, rub, tit, foto, uit, *r = sys.argv
        h = int(r[1]) if len(r) > 1 else 1350
        schiet([(tegel(merk, vorm, rub, tit, foto, r[0] if r else 'center', h), uit, 1080, h)])
    if c == 'hoogtepunten':
        (R/'output/hoogtepunten').mkdir(exist_ok=True)
        schiet([(hoogtepunt(k, n), R/f'output/hoogtepunten/{k}-{i}-{n.lower().replace(" ", "-")}.jpg', 1080, 1920) for k in HP for i, n in enumerate(HP[k], 1)])
    if c == 'voorbeeld':
        T = pathlib.Path('/tmp/raster'); T.mkdir(exist_ok=True)
        V = ['foto', 'licht', 'kleur']
        schiet([(tegel(k, V[i % 3], RUB[k][i % 6], t, R/f, pos), T/f'{k}{i}.jpg', 1080, 1350) for k in VB for i, (t, f, pos) in enumerate(VB[k])])
        for k in VB:
            m = M[k]
            hp = ''.join(f'<div class=h><div class=c>{icoon(n, m["acc"], 76)}</div>{n}</div>' for n in HP[k])
            g = ''.join(f'<img src="{b64(T/f"{k}{i}.jpg")}">' for i in range(9))
            schiet([(f'''<!doctype html><meta charset=utf-8><style>{fonts()}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1870px;background:#fff;font:400 25px Inter;color:#1c1c1c}}
            .k{{padding:36px 40px 26px;display:flex;align-items:center;gap:30px}}.a{{width:150px;height:150px;border-radius:50%;background:{m["bg"]};display:flex;align-items:center;justify-content:center}}.a img{{width:112px}}
            b{{font:500 36px Inter;display:block;margin-bottom:6px}}.r{{display:flex;justify-content:space-between;padding:0 34px 34px}}.h{{width:158px;text-align:center;font-size:23px}}.c{{width:132px;height:132px;border-radius:50%;background:{m["bg"]};margin:0 auto 12px;display:flex;align-items:center;justify-content:center}}
            .g{{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}}.g img{{width:100%;aspect-ratio:3/4;object-fit:cover;display:block}}</style>
            <div class=k><div class=a><img src="{logo(k,"wit")}"></div><div><b>{m["naam"]}</b>{m["site"]}</div></div><div class=r>{hp}</div><div class=g>{g}</div>''', R/f'output/raster-voorbeeld-{k}.jpg', 1080, 1870)])
