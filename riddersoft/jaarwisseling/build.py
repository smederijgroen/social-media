"""RidderSoft LinkedIn-beelden voor 29 december 2026 t/m 2 januari 2027. 5 beelden, 1080x1350.
Feiten uit riddersoft/lancering/campagne.md (post 3, blog 3) en de goedgekeurde plugin-tekst van 21 december.
Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <map voor html>. Daarna elk html-bestand met Chrome als jpg opslaan (1080x1350)."""
import sys, os
nm, uit = sys.argv[1], sys.argv[2]
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
h2{margin-top:56px}
.pr{list-style:none;margin-top:52px;background:#fff;border-radius:24px;padding:12px 48px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.pr li{display:flex;align-items:center;gap:32px;padding:30px 0;border-bottom:2px solid #E3E8EE}
.pr li:last-child{border-bottom:0}.pr .chk{width:56px;height:56px;flex:none}
.pr .n{font-family:'Bricolage';font-weight:600;font-size:56px;color:#2F6FE4;width:56px;flex:none}
.pr .w{font-family:'Bricolage';font-weight:600;font-size:44px;letter-spacing:-.01em;line-height:1.12;display:block}
.pr .s{display:block;font-size:30px;color:#4E5D6E;margin-top:8px}
.ex{font-size:34px;line-height:1.35;color:#4E5D6E;margin-top:44px}
.groot{font-family:'Bricolage';font-weight:600;font-size:430px;line-height:.9;letter-spacing:-.05em;color:#2F6FE4;margin-top:90px}
.gs{font-family:'Bricolage';font-weight:600;font-size:64px;line-height:1.1;margin-top:28px}
"""
def lijst(rijen, nummer=False):
    return '<ul class="pr">' + "".join(
        f'<li>{f"<span class=n>{i}</span>" if nummer else CHECK}<span><span class="w">{w}</span>{f"<span class=s>{s}</span>" if s else ""}</span></li>'
        for i, (w, s) in enumerate(rijen, 1)) + '</ul>'
beelden = {
 "van-wie-is-uw-website": ("Van wie is uw website?", lijst([("De code", "Van u"), ("Uw data", "Van u"), ("Uw omgeving", "Gaat mee bij afkoop")])
    + '<p class="ex">Die afspraak staat op papier, voor we beginnen.</p>'),
 "vijf-vragen": ("Vijf vragen voor u een website laat maken", lijst([("Staat de prijs vast?", ""), ("Kan ik zelf teksten en foto's aanpassen?", ""),
    ("Van wie is de website?", ""), ("Wat als iets niet werkt?", ""), ("Word ik gevonden?", "")], True)),
 "gratis-herstel": ("Een fout in wat wij bouwden?", '<div class="groot">12</div><div class="gs">maanden gratis herstel</div><p class="ex">Dat staat op papier, voor we beginnen.</p>'),
 "nieuwjaar-2027": ("Een goed en gezond", '<div class="groot" style="margin-top:150px;font-size:400px">2027</div><p class="ex" style="margin-top:70px;font-size:42px">Namens RidderSoft.</p>'),
 "ridderseo": ("Zie vooraf hoe u in Google staat", lijst([("SEO-score", "Direct in de editor"), ("Google-voorbeeld", "Voordat u publiceert"), ("Gratis plugin", "Voor WordPress")])
    + '<p class="ex">RidderSEO, op plugin.riddersoft.nl</p>'),
}
for naam, (kop, inhoud) in beelden.items():
    open(f"{uit}/riddersoft-{naam}.html", "w").write(
        f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body><section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2>{kop}<span class="cur"></span></h2>{inhoud}<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section></body></html>')
