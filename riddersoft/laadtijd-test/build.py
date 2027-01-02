"""RidderSoft-beeld, 12 januari 2027: de laadtijdtest zonder wifi. LinkedIn 1080x1350 of Google 1200x900.
Bron van de grens van 2,5 seconden: web.dev/articles/lcp (Largest Contentful Paint). Huisstijl van riddersoft/herroepingsknop/build.py.
Gebruik: python3 build.py <map-met-node_modules> <uit.html> [google]. Daarna met Chrome als jpg opslaan."""
import sys, os
nm = sys.argv[1]
google = len(sys.argv) > 3 and sys.argv[3] == "google"
src = open(os.path.join(os.path.dirname(__file__), "..", "herroepingsknop", "build.py")).read()
exec(src.split("N = 10")[0])  # FACE, LOGO, CHECK, CSS
EXTRA = """
h2{margin-top:60px;font-size:92px}
.s{display:flex;align-items:center;gap:30px;font-size:42px;font-weight:500;padding:26px 0;border-bottom:2px solid #D9E0E8}
.s b{font-family:'Bricolage';font-weight:600;font-size:46px;color:#2F6FE4;width:44px}
.lijst{margin-top:44px}
.m{background:#fff;border-radius:24px;padding:44px;margin-top:52px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28)}
.m .g{font-family:'Bricolage';font-weight:600;font-size:104px;line-height:1;letter-spacing:-.02em}
.m p{font-size:36px;line-height:1.32;color:#4E5D6E;margin-top:18px}
.balk{height:16px;border-radius:8px;background:#E3E8EE;margin-top:32px;overflow:hidden}.balk i{display:block;height:100%;width:42%;background:#2F6FE4;border-radius:8px}
"""
if google:
    EXTRA += """
section{width:1200px;height:900px;padding:60px 72px 0}
h2{font-size:72px;margin-top:40px;text-wrap:balance}
.twee{display:grid;grid-template-columns:1fr 1fr;gap:56px;margin-top:40px;align-items:start}.lijst,.m{margin-top:0}
.s{font-size:35px;gap:20px;padding:25px 0}.s b{font-size:38px;width:32px}
.m{padding:36px}.m .g{font-size:76px}.m p{font-size:30px}.voet{left:72px;right:72px;bottom:52px}
"""
stappen = ["Zet de wifi uit op uw telefoon", "Open uw eigen website", "Tel tot u kunt lezen wat u doet"]
html = (f'<section class="staal"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div></div>'
        '<h2>Hoe snel opent uw website zonder wifi?<span class="cur"></span></h2><div class="twee"><div class="lijst">'
        + "".join(f'<div class="s"><b>{i}</b>{t}</div>' for i, t in enumerate(stappen, 1)) +
        '</div><div class="m"><div class="g">2,5 seconden</div><p>Staat het belangrijkste dan in beeld? Dat noemt Google goed.</p><div class="balk"><i></i></div></div></div>'
        '<div class="voet"><div class="lijn"><i style="width:100%"></i></div><span>riddersoft.nl</span></div></section>')
open(sys.argv[2], "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}{EXTRA}</style><body>{html}</body></html>')
