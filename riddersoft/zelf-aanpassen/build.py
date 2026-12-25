"""RidderSoft LinkedIn-beeld: zelf aanpassen in uw eigen beheeromgeving. 1 beeld, 1080x1350.
Feiten uit riddersoft/lancering/campagne.md (blog 1: beheeromgeving waarin u modellen en opties zelf aanpast;
blog 3: eigen beheeromgeving voor teksten, foto's en projecten). Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS

rijen = [("Teksten en foto's", "Op uw website"),
         ("Projecten", "Nieuw werk zelf online zetten"),
         ("Modellen en opties", "In uw 3D-configurator")]
EXTRA = """
.pr{list-style:none;margin-top:56px;background:#fff;border-radius:24px;padding:16px 48px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.pr li{display:flex;align-items:center;gap:32px;padding:34px 0;border-bottom:2px solid #E3E8EE}
.pr li:last-child{border-bottom:0}
.pr .chk{width:56px;height:56px;flex:none}
.pr .w{font-family:'Bricolage';font-weight:600;font-size:48px;letter-spacing:-.01em;line-height:1.1;display:block}
.pr .s{display:block;font-size:30px;color:#4E5D6E;margin-top:8px}
.ex{font-size:32px;line-height:1.35;color:#4E5D6E;margin-top:44px;max-width:900px}
"""
li = "".join(f'<li>{CHECK}<span><span class="w">{w}</span><span class="s">{s}</span></span></li>' for w, s in rijen)
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2 style="margin-top:56px">Zelf aanpassen, zonder te bellen<span class="cur"></span></h2>'
        f'<ul class="pr">{li}</ul>'
        f'<p class="ex">Onze websites en configurators krijgen een eigen beheeromgeving.</p>'
        f'<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
