"""Carrousels RidderSoft Instagram januari (16, 21 en 30 jan), 1080x1350.
Gebruik: python3 carrousels.py <map met node_modules/@fontsource> <uit.html>, daarna node carrousels.js <uit.html> <map output>
Prijzen en feiten: riddersoft.nl/pakketten, /website-laten-maken-prijs en /cases/bertvosautos, gecontroleerd 30 dec 2026."""
import base64, os, sys
HIER = os.path.dirname(os.path.abspath(__file__)); NM, UIT = sys.argv[1:3]
def font(n, d, p):
    return f"@font-face{{font-family:'{n}';font-weight:{d};src:url(data:font/woff2;base64,{base64.b64encode(open(f'{NM}/node_modules/@fontsource/{p}/files/{p}-latin-{d}-normal.woff2','rb').read()).decode()}) format('woff2')}}"
F = font("Bricolage", 600, "bricolage-grotesque") + font("Schibsted", 500, "schibsted-grotesk") + font("Plex", 400, "ibm-plex-sans")
LOGO = open(f"{HIER}/../../logos/riddersoft-logo.svg").read()
CSS = """*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;color:#16181C;font:500 38px/1.35 Schibsted}
section{position:relative;width:1080px;height:1350px;background:#F1F4F7;overflow:hidden;padding:72px 84px}
.merk{display:flex;align-items:center;gap:16px;font:400 30px Plex}.merk svg{width:54px;height:54px}
h2{font:600 84px/1.05 Bricolage;letter-spacing:-.025em;margin-top:44px}h2.g{font-size:116px;margin-top:150px}
.voet{position:absolute;left:84px;right:84px;bottom:60px;display:flex;align-items:center;gap:22px;font-size:30px;color:#4E5D6E}.voet i{flex:1;height:3px;background:#D3DBE4;position:relative}.voet b{position:absolute;left:0;top:0;height:3px;background:#2F6FE4}
.sub{color:#4E5D6E;font-size:42px;margin-top:32px;max-width:860px}
.paar{position:absolute;left:84px;right:84px;bottom:0;display:flex;gap:32px}.paar div{flex:1;font-size:32px;color:#4E5D6E}.paar span{display:block;height:810px;margin-top:16px;border-radius:28px 28px 0 0;overflow:hidden;box-shadow:0 0 0 2px #D3DBE4}.paar img{width:100%;display:block}.paar .n{color:#2F6FE4}.paar .n span{box-shadow:0 0 0 4px #2F6FE4}
ul{list-style:none;margin-top:52px}li{display:flex;gap:28px;align-items:center;justify-content:space-between;padding:29px 0;border-top:2px solid #D3DBE4;font-size:44px;line-height:1.2}li:last-child{border-bottom:2px solid #D3DBE4}li em{font:600 44px Bricolage;white-space:nowrap;text-align:right}li small{display:block;font:500 30px Schibsted;color:#4E5D6E}
li svg{width:44px;height:44px;flex:none}li.v{justify-content:flex-start}
.prijs{font:600 260px/1 Bricolage;letter-spacing:-.05em;color:#2F6FE4;margin-top:110px}.prijs+h2{margin-top:36px}
.tel{position:absolute;left:290px;top:560px;width:500px;height:900px;border-radius:64px;border:12px solid #16181C;background:#fff;padding:70px 38px;font-size:34px}
.lat{height:26px;border-radius:13px;background:#E3E8EE;margin-bottom:22px}.knop{background:#2F6FE4;color:#fff;border-radius:20px;text-align:center;padding:26px 0;font-size:38px}.veld{border:2.5px solid #C5CFDA;border-radius:16px;padding:22px 26px;color:#4E5D6E;margin-bottom:22px}
.tik{position:absolute;width:110px;height:110px;border-radius:50%;background:rgba(22,24,28,.28);border:5px solid #fff}
"""
JA = '<svg viewBox="0 0 24 24" fill="none" stroke="#2F6FE4" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5.5 5.5L20 6.5"/></svg>'
b = lambda n: f"file://{HIER}/bron/{n}.webp"
paar = lambda s: f'<div class="paar"><div>Oud<span><img src="{b("oud-"+s)}"></span></div><div class="n">Nieuw<span><img src="{b("nieuw-"+s)}"></span></div></div>'
ja = lambda *r: "<ul>" + "".join(f'<li class="v">{JA}<span>{x}</span></li>' for x in r) + "</ul>"
rij = lambda *r: "<ul>" + "".join(f"<li><span>{a}</span><em>{p}{f'<small>{k}</small>' if k else ''}</em></li>" for a, p, k in r) + "</ul>"
C = {
 "bertvos": [
  ("<h2>Links de oude site.<br>Rechts de nieuwe.</h2>" + paar("home"), 0),
  ("<h2>Meteen auto's zien,<br>niet eerst filters.</h2>" + paar("occasions"), 0),
  ("<h2>Elke auto kreeg een<br>eigen pagina.</h2>" + paar("auto"), 0),
  ("<h2>Bellen of appen,<br>meteen bovenaan.</h2>" + paar("contact"), 0),
  ('<h2 class="g">Bert voert een auto één keer in.</h2><p class="sub">In het programma dat hij al gebruikte. De website volgt vanzelf, met foto\'s en een film per auto.</p>', 1),
  ('<h2 class="g">Hoe oud is uw website?</h2><p class="sub">Vertel het in een reactie. De hele case van Bert Vos Auto\'s staat op riddersoft.nl/cases/bertvosautos</p>', 1)],
 "website-895": [
  ('<div class="prijs">€895</div><h2>voor een website.<br>Dit zit erin.<br>En dit niet.</h2><p class="sub">Eenmalig, exclusief btw</p>', 1),
  ("<h2>Dit zit erin</h2>" + ja("Tot 5 pagina's", "Ontwerp in uw huisstijl", "Teksten die vindbaar zijn in Google en AI", "Contact- en offerteformulier", "Eigen inlog om zelf teksten en foto's aan te passen", "Domein koppelen en live zetten"), 1),
  ("<h2>Dit zit er niet in</h2>" + rij(("Hosting", "vanaf €19", "per maand"), ("Tot 10 pagina's, met projecten en nieuws", "€1.295", "in plaats van €895"), ("3D-configurator", "vanaf €2.950", "plus €49 per maand"), ("Webshop", "aparte prijs", "")) + '<p class="sub" style="font-size:34px">Alle prijzen zijn exclusief btw.</p>', 1),
  ("<h2>Wat betaalt u<br>per maand?</h2>" + rij(("Alleen hosting", "€19", "per jaar vooruit betaald"), ("Hosting en onderhoud, met updates en 30 minuten aanpassingen", "€49", "afspraak voor een jaar")) + '<p class="sub" style="font-size:34px">Exclusief btw.</p>', 1),
  ('<h2 class="g">U weet de prijs vooraf.</h2><p class="sub">Geen meerwerk zonder uw akkoord. En zit er in het eerste jaar een fout in wat wij bouwden, dan lossen we die gratis op.</p>', 1),
  ('<h2 class="g">Bewaar deze voor later.</h2><p class="sub">Alle prijzen staan gewoon online: riddersoft.nl/pakketten</p>', 1)],
 "telefoontest": [
  ('<h2 class="g" style="margin-top:44px">Pak uw telefoon en open uw eigen website.</h2><div class="tel" style="top:690px"><div class="veld" style="border-radius:40px">uwbedrijf.nl</div><div class="lat" style="height:200px;border-radius:20px"></div><div class="lat"></div><div class="lat" style="width:70%"></div></div>', 1),
  ('<h2>1. Tel de seconden</h2><p class="sub">Langer dan drie? Dan haakt volgens Google ruim de helft af.</p><div class="tel"><div class="veld" style="border-radius:40px">uwbedrijf.nl</div><div class="lat" style="height:12px"><div style="width:38%;height:12px;border-radius:6px;background:#2F6FE4"></div></div><p style="font:600 170px/1 Bricolage;text-align:center;margin-top:120px">3 s</p></div>', 1),
  ('<h2>2. Bel uzelf</h2><p class="sub">Ziet u uw nummer meteen? En belt de telefoon als u erop tikt?</p><div class="tel"><div class="lat" style="height:230px;border-radius:20px"></div><div class="lat"></div><div class="lat" style="width:70%"></div><div class="knop" style="margin-top:48px">Bel ons</div></div><div class="tik" style="left:665px;top:1055px"></div>', 1),
  ('<h2>3. Vraag iets aan</h2><p class="sub">Vul uw eigen formulier in. Komt het aan? En weet u dan genoeg om te antwoorden?</p><div class="tel" style="top:600px"><div class="veld">Naam</div><div class="veld">Telefoon</div><div class="veld" style="height:190px">Uw vraag</div><div class="knop">Versturen</div></div>', 1),
  ('<h2>4. Zoek uzelf op</h2><p class="sub">Typ in Google wat u doet en uw plaats. Vraag het daarna ook aan ChatGPT.</p><div class="tel" style="top:600px"><div class="veld" style="border-radius:40px">uw vak + uw plaats</div>' + '<div class="lat" style="width:55%;background:#BFD3F7;margin-top:44px"></div><div class="lat"></div><div class="lat" style="width:80%"></div>' * 3 + '</div>', 1),
  ('<h2 class="g">Vier keer goed?</h2><p class="sub">Dan doet uw website het prima. Ging er iets mis, doe dan de gratis websitescan op riddersoft.nl. U heeft de uitslag in 1 minuut.</p>', 1)],
}
uit = ""
for naam, dias in C.items():
    for n, (h, v) in enumerate(dias, 1):
        voet = f'<div class="voet"><i><b style="width:{100*n/len(dias):.0f}%"></b></i>riddersoft.nl</div>' if v and "tel" not in h.split('class="')[-1] and 'class="tel"' not in h else ""
        uit += f'<section id="riddersoft-carrousel-{naam}-{n:02d}"><div class="merk">{LOGO}RidderSoft</div>{h}{voet}</section>'
open(UIT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{F}{CSS}</style><body>{uit}</body></html>')
