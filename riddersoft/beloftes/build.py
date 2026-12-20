"""RidderSoft LinkedIn-beeld: vier afspraken op papier (campagne post 3). 1 beeld, 1080x1350.
Gebruikt de huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS

punten = [("Vaste prijs vooraf", "Geen meerwerk zonder uw akkoord."),
          ("12 maanden gratis herstel", "Zit er een fout in wat wij bouwden, dan lossen we die op."),
          ("De code en de data zijn van u", "Bij afkoop krijgt u alles mee."),
          ("Reactie binnen 1 werkdag", "U praat met degene die het bouwt.")]
EXTRA = """
.afs{list-style:none;margin-top:60px}
.afs li{display:flex;gap:30px;align-items:flex-start;padding:30px 0;border-bottom:2px solid #DDE3EA}
.afs li:last-child{border-bottom:0}
.afs .n{font-family:'Bricolage';font-weight:600;font-size:64px;line-height:1;color:#2F6FE4;width:56px;font-variant-numeric:tabular-nums}
.afs b{display:block;font-family:'Bricolage';font-weight:600;font-size:46px;letter-spacing:-.01em;line-height:1.1}
.afs span.t{display:block;font-size:32px;line-height:1.3;color:#4E5D6E;margin-top:10px}
"""
li = "".join(f'<li><span class="n">{i+1}</span><div><b>{k}</b><span class="t">{t}</span></div></li>' for i, (k, t) in enumerate(punten))
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2 style="margin-top:72px">Vier afspraken op papier<span class="cur"></span></h2>'
        f'<p class="lead" style="font-size:38px;margin-top:24px">Voor we beginnen, weet u waar u aan toe bent.</p>'
        f'<ul class="afs">{li}</ul>'
        f'<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
