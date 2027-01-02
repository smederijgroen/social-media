"""RidderSoft-beeld, 14 januari 2027: pdf of e-factuur. LinkedIn 1080x1350 of Google 1200x900.
Bron: riddersoft.nl/kennisbank/e-facturen-verplicht-2030/ en rijksoverheid.nl (11 september 2026). Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html> [google]. Daarna met Chrome als jpg opslaan."""
import sys, os
nm = sys.argv[1]
google = len(sys.argv) > 3 and sys.argv[3] == "google"
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
h2{margin-top:60px;font-size:92px;text-wrap:balance}
.twee{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:60px}
.k{background:#fff;border-radius:24px;padding:40px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.k.d{background:#16181C;color:#fff}.k.d p{color:#C9D2DC}
.g{font-family:'Bricolage';font-weight:600;font-size:60px;line-height:1;letter-spacing:-.02em}
.k p{font-size:36px;line-height:1.32;color:#4E5D6E;margin-top:22px}
.r{height:12px;border-radius:6px;background:#E3E8EE;margin-top:20px}.r:first-of-type{margin-top:34px}
.v{display:flex;justify-content:space-between;border-top:2px solid #333A45;padding:16px 0;font-size:30px;color:#C9D2DC}.v b{font-weight:600;color:#fff}
.vs{margin-top:30px}
.dat{margin-top:48px;font-size:42px;line-height:1.35;font-weight:500}.dat b{color:#2F6FE4;font-weight:600}
"""
if google:
    EXTRA += """
section{width:1200px;height:900px;padding:56px 72px 0}
h2{font-size:68px;margin-top:34px}.twee{margin-top:34px;gap:32px}.k{padding:30px 34px}.g{font-size:48px}.k p{font-size:28px;margin-top:14px}
.v{font-size:25px;padding:11px 0}.vs{margin-top:20px}.r{margin-top:17px}.r:first-of-type{margin-top:24px}
.dat{margin-top:30px;font-size:33px}.voet{left:72px;right:72px;bottom:48px}
"""
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        '<h2>Een pdf is geen e-factuur<span class="cur"></span></h2><div class="twee">'
        '<div class="k"><div class="g">Pdf</div><p>Gemaakt om te lezen, niet om in te lezen.</p>'
        + "".join(f'<div class="r" style="width:{w}%"></div>' for w in (100, 82, 94, 60)) +
        '</div><div class="k d"><div class="g">E-factuur</div><p>Het boekhoudprogramma leest het zelf in.</p><div class="vs">'
        + "".join(f'<div class="v"><span>{n}</span><b>✓</b></div>' for n in ("Bedrag", "Btw", "Factuurnummer")) +
        '</div></div></div><div class="dat">Plan van het kabinet: tussen bedrijven verplicht vanaf <b>1 juli 2030</b></div>'
        '<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
