"""RidderSoft LinkedIn-beeld, 11 januari 2027: twee berichten naast elkaar, een leeg en een compleet. 1 beeld, 1080x1350.
Het voorbeeld is verzonnen en heet op het beeld ook 'voorbeeld'. Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>. Daarna met Chrome als jpg opslaan (1080x1350)."""
import sys, os
nm = sys.argv[1]
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
h2{margin-top:44px}
.k{background:#fff;border-radius:24px;padding:36px 44px;margin-top:36px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.k .l{font-size:28px;color:#4E5D6E}.k .q{font-family:'Bricolage';font-weight:600;font-size:46px;line-height:1.15;margin-top:12px}
.k.a{border-left:10px solid #C3CCD6}.k.b{border-left:10px solid #2F6FE4}
.k table{width:100%;border-collapse:collapse;margin-top:14px}.k td{font-size:34px;padding:15px 0;border-bottom:2px solid #E3E8EE}.k tr:last-child td{border-bottom:0;padding-bottom:0}
.k td:first-child{color:#4E5D6E;width:270px}.k td:last-child{font-weight:600}
"""
rijen = [("Wat", "Model 2, met extra optie"), ("Maten", "Ingevuld"), ("Aantal", "3 stuks"), ("Wanneer", "Voor 1 maart"), ("Foto", "Toegevoegd")]
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        '<h2>Welke aanvraag kunt u vandaag beantwoorden?<span class="cur"></span></h2>'
        '<div class="k a"><div class="l">Voorbeeld 1</div><div class="q">Graag een prijs. Kunt u mij bellen?</div></div>'
        '<div class="k b"><div class="l">Voorbeeld 2</div><table>' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rijen) + '</table></div>'
        '<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
