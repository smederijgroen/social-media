"""RidderSoft LinkedIn-beeld: open over prijzen (campagne post 5). 1 beeld, 1080x1350.
Prijzen van riddersoft.nl, gecontroleerd op 29 december 2026 (website is nu vanaf €895). Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS

rijen = [("Website", "vanaf", "€895", ""),
         ("3D-configurator", "vanaf", "€2.950", ""),
         ("Offerte-app met klantportaal", "vanaf", "€4.950", ""),
         ("Hosting en onderhoud", "vanaf", "€49", "per maand")]
EXTRA = """
.pr{list-style:none;margin-top:48px;background:#fff;border-radius:24px;padding:16px 48px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.pr li{display:flex;align-items:baseline;justify-content:space-between;gap:24px;padding:26px 0;border-bottom:2px solid #E3E8EE}
.pr li:last-child{border-bottom:0}
.pr .w{font-family:'Bricolage';font-weight:600;font-size:44px;letter-spacing:-.01em;line-height:1.1;max-width:520px}
.pr .p{text-align:right;white-space:nowrap}
.pr .v{font-size:28px;color:#4E5D6E;margin-right:12px}
.pr .b{font-family:'Bricolage';font-weight:600;font-size:64px;letter-spacing:-.02em;color:#16181C;font-variant-numeric:tabular-nums}
.pr .m{display:block;font-size:26px;color:#4E5D6E;margin-top:4px}
.ex{font-size:30px;line-height:1.35;color:#4E5D6E;margin-top:36px;max-width:900px}
"""
li = "".join(f'<li><span class="w">{w}</span><span class="p"><span class="v">{v}</span><span class="b">{b}</span>{f"<span class=m>{m}</span>" if m else ""}</span></li>' for w, v, b, m in rijen)
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2 style="margin-top:56px">Onze prijzen staan gewoon online<span class="cur"></span></h2>'
        f'<ul class="pr">{li}</ul>'
        f'<p class="ex">Vanaf-prijzen, exclusief btw. Na de gratis aanvraag-scan krijgt u een vaste prijs voor uw situatie.</p>'
        f'<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
