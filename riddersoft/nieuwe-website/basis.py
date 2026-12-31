"""Gedeeld: letters, logo, kleuren en getekende beelden voor reel en carrousel 'compleet nieuwe website'."""
import os
HIER = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HIER, "..", "stemfilms", "build_film.py")).read()
_ns = {}
exec(_src[_src.index("SHIELD ="):_src.index("CSS =")], _ns)  # logo ongewijzigd uit de bestaande film
logo = _ns["logo"]
def face(nm):
    F = [("Bricolage", 600, "bricolage-grotesque", "600"), ("Schibsted", 400, "schibsted-grotesk", "400"),
         ("Schibsted", 500, "schibsted-grotesk", "500"), ("Plex", 400, "ibm-plex-sans", "400"), ("Caveat", 600, "caveat", "600")]
    return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(file://{nm}/node_modules/@fontsource/{p}/files/{p}-latin-{g}-normal.woff2) format('woff2')}}" for n, w, p, g in F)
WM = '<span class="wm">Ridder<span>soft</span></span>'
BASIS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Schibsted';color:#16181C;overflow:hidden}
.kop{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em}
.wm{font-family:'Plex';letter-spacing:.32em;text-transform:uppercase}.wm span{color:#4E5D6E}
.abs{position:absolute}
.foto{display:block;width:100%;height:100%}
.knop{display:flex;align-items:center;justify-content:center;border-radius:999px;background:#16181C;color:#fff;font-weight:500;white-space:nowrap}
.pil{display:inline-flex;align-items:center;gap:10px;border-radius:999px;font-weight:500;white-space:nowrap}
.schaduw{box-shadow:0 2px 4px rgba(41,48,61,.05),0 30px 70px -30px rgba(41,48,61,.4)}
"""
def foto(v=0):
    """Rustig getekend beeld (vaas en vormen), vier varianten. Geen echt product."""
    lucht = ["#EFE6D8", "#DFE6ED", "#F3DFD1", "#E4E8E2"][v]
    vormen = [
        '<circle cx="585" cy="150" r="92" fill="#EE8A3C"/><path d="M0 330 Q190 215 400 300 T800 260 V450 H0Z" fill="#C9B79C"/><path d="M0 385 Q240 300 470 365 T800 340 V450 H0Z" fill="#4E5D6E"/><path d="M212 372 V190 a62 62 0 0 1 124 0 V372Z" fill="#16181C"/><path d="M234 372 V194 a40 40 0 0 1 80 0 V372Z" fill="#F7F3EC"/>',
        '<rect y="330" width="800" height="120" fill="#B9C5D1"/><path d="M330 340 q-60 -110 25 -170 v-60 h90 v60 q85 60 25 170Z" fill="#4E5D6E"/><path d="M400 110 q-20 -60 -70 -80 M400 110 q15 -60 65 -90" stroke="#16181C" stroke-width="7" fill="none"/>',
        '<rect y="330" width="800" height="120" fill="#D9A183"/><rect x="265" y="180" width="270" height="165" rx="18" fill="#A7492A"/><rect x="265" y="180" width="270" height="44" rx="18" fill="#8A3A20"/><path d="M330 180 v-40 a70 70 0 0 1 140 0 v40" fill="none" stroke="#16181C" stroke-width="12"/>',
        '<rect y="330" width="800" height="120" fill="#BCC4B8"/><circle cx="400" cy="205" r="92" fill="#F7F3EC"/><path d="M400 295 v40 M330 345 h140" stroke="#16181C" stroke-width="16" stroke-linecap="round"/><circle cx="400" cy="205" r="48" fill="#EE8A3C"/>'][v]
    return f'<svg class="foto" viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice"><rect width="800" height="450" fill="{lucht}"/>{vormen}</svg>'
def check(k="#2F6FE4", s=34, w=2.8):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" style="flex:none"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def mand(s=44):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M3 4h3l2.2 11h9.6L20 7.5H7" fill="none" stroke="#16181C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9.5" cy="19" r="1.5" fill="#16181C"/><circle cx="16.5" cy="19" r="1.5" fill="#16181C"/></svg>'
PIJL = '<svg viewBox="0 0 24 24" width="76" height="76"><path d="M5 3l14 8.2-6.2 1.5L9.6 19z" fill="#16181C" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/></svg>'
