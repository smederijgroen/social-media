"""RidderSoft LinkedIn-beeld: één keer invoeren (koppelingen). 1 beeld, 1080x1350.
Feiten van riddersoft.nl, dienst Koppelingen en integraties. Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html> [google]. Google is 1200x900."""
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])
EXTRA = """
.sch{position:relative;height:640px;margin-top:64px}.sch svg{position:absolute;inset:0;width:912px;height:640px}
.b{position:absolute;background:#fff;border-radius:22px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28);font-family:'Bricolage';font-weight:600;font-size:44px;display:flex;align-items:center;justify-content:center;width:372px;height:132px;letter-spacing:-.01em}
.b.in{left:0;top:234px;height:172px;background:#16181C;color:#fff;font-size:46px;line-height:1.1;text-align:center}
.b.r{right:0}.ex{font-size:34px;line-height:1.35;color:#4E5D6E;margin-top:44px}
"""
if len(sys.argv) > 3 and sys.argv[3] == "google":
    EXTRA += """
section{width:1200px;height:900px;padding:56px 72px 0}
h2{font-size:64px;margin-top:36px!important}.sch{zoom:.74;margin:48px auto 0;width:1232px}.sch svg{left:160px}.b.in{left:160px}.b.r{right:160px}.voet{left:72px;right:72px;bottom:48px}
"""
doel = [("Boekhouding", 0), ("E-mail", 254), ("Agenda", 508)]
lijn = "".join(f'<path d="M372 320H456V{y+66}H540" fill="none" stroke="#2F6FE4" stroke-width="5" stroke-linejoin="round"/><circle cx="540" cy="{y+66}" r="9" fill="#2F6FE4"/>' for _, y in doel)
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        f'<h2 style="margin-top:56px">Eén keer invoeren, overal beschikbaar<span class="cur"></span></h2>'
        f'<div class="sch"><svg viewBox="0 0 912 640">{lijn}</svg><div class="b in">Uw gegevens</div>'
        + "".join(f'<div class="b r" style="top:{y}px">{n}</div>' for n, y in doel) +
        f'</div><div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
