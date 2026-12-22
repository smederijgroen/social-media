"""RidderSoft LinkedIn-carrousel (stijl "Dossier"): case Bert Vos Auto's, van oude naar nieuwe website. 10 dia's, 1080x1350.
Gebruik: python3 build.py <map met node_modules/@fontsource> <riddersoft-repo> <uit.html>"""
import sys, os, base64, io
from PIL import Image
NM, SITE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
basis = os.environ.get("BASIS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "herroepingsknop", "build.py")
exec(open(basis).read().split("\nN = 10")[0].replace("NM, OUT = sys.argv[1], sys.argv[2]", ""))
def foto(naam, h=1000):
    im = Image.open(f"{SITE}/public/img/projecten/bertvosautos/{naam}.webp").convert("RGB"); w0, h0 = im.size
    im = im.crop((0, 0, w0, min(h0, int(w0 * 2.05)))); im = im.resize((int(im.width * h / im.height), h))
    b = io.BytesIO(); im.save(b, "JPEG", quality=88); return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
CSS += """
.duo{position:absolute;left:84px;right:84px;bottom:150px;display:flex;gap:44px;justify-content:center}
.tel{position:relative;width:346px}
.tel img{display:block;width:100%;border-radius:34px;border:9px solid #16181C;box-shadow:0 30px 60px -30px rgba(22,24,40,.5)}
.tel.oud img{border-color:#C9D2DC;filter:saturate(.75)}
.tel span{position:absolute;left:50%;top:-22px;transform:translateX(-50%);border-radius:999px;padding:8px 26px;font-size:28px;font-weight:500;white-space:nowrap}
.tel.oud span{background:#A7492A;color:#fff}.tel.nieuw span{background:#2F6FE4;color:#fff}
h2.k{font-size:68px;margin-top:56px}
p.t{font-size:36px;line-height:1.3;color:#4E5D6E;margin-top:16px;max-width:900px}
.een{position:absolute;right:84px;bottom:140px;width:372px}
.een img{display:block;width:100%;border-radius:34px;border:9px solid #16181C;box-shadow:0 30px 60px -30px rgba(22,24,40,.5)}
.pl{display:flex;gap:26px;align-items:baseline;padding:24px 0;border-bottom:2px solid #DDE3EA;font-size:36px;line-height:1.28}
.pl:last-child{border-bottom:0}.pl b{font-family:'Bricolage';font-weight:600;font-size:40px;letter-spacing:-.01em;flex:none;width:330px}
.pl span{color:#4E5D6E}
"""
N = 10
def dia(i, klas, inhoud, veeg="Veeg verder"):
    pct = round(i / N * 100)
    v = f'<span class="veeg">{veeg} →</span>' if i < N else '<span>riddersoft.nl</span>'
    return (f'<section class="{klas}"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div>'
            f'<span class="nr">{i}/{N}</span></div>{inhoud}'
            f'<div class="voet"><div class="lijn"><i style="width:{pct}%"></i></div>{v}</div></section>')
def paar(i, klas, titel, tekst, oud, nieuw):
    return dia(i, klas, f'''<h2 class="k">{titel}</h2><p class="t">{tekst}</p>
<div class="duo"><div class="tel oud"><span>Oud</span><img src="{foto(oud, 760)}"></div><div class="tel nieuw"><span>Nieuw</span><img src="{foto(nieuw, 760)}"></div></div>''')
D = []
D.append(dia(1, "", f'''<span class="stap" style="margin-top:70px">Case: Bert Vos Auto's, Lienden</span>
<h1 style="font-size:88px;margin-top:18px;max-width:500px">Van oude site naar eigen showroom<span class="cur"></span></h1>
<p class="lead" style="max-width:440px">De nieuwe website staat live.</p>
<div class="een"><img src="{foto("nieuw-home", 900)}"></div>'''))
D.append(dia(2, "staal", '''<span class="stap">Het probleem</span><h2>De auto's stonden los van de site</h2>
<p class="lead">De oude site draaide ook op WordPress. Maar de auto's stonden in een <b>los kader van de voorraadsoftware</b>.</p>
<p class="lead">Het moest een site worden die net zo verzorgd is als de auto's, zonder dat Bert een auto twee keer hoeft in te voeren.</p>'''))
D.append(paar(3, "", "Homepage", "Van een foto met tekst eroverheen naar een filmisch begin met één duidelijke knop naar de auto's.", "oud-home", "nieuw-home"))
D.append(paar(4, "zand", "Occasions", "De filters namen eerst het halve scherm in. Nu staan ze op één regel en ziet u meteen de eerste auto.", "oud-occasions", "nieuw-occasions"))
D.append(paar(5, "", "Pagina per auto", "Van een lange tabel naar een eigen pagina: groot beeld, prijs en de belangrijkste gegevens bovenaan.", "oud-auto", "nieuw-auto"))
D.append(paar(6, "mist", "Contact", "Bellen, WhatsApp, mail, route en openingstijden staan direct bij elkaar.", "oud-contact", "nieuw-contact"))
plug = [("Autobedrijf", "beheert de voorraad en geeft elke auto een eigen pagina"), ("VWE Import", "zet auto's uit VWE met foto's op de site"),
        ("Autofilm", "maakt van de foto's een korte film per auto"), ("Autobeurzen", "agenda met een pagina per beurs"), ("RidderShield", "controleert de beveiliging van de site")]
D.append(dia(7, "", '<span class="stap">Wat eronder zit</span><h2>Vijf eigen plugins</h2><div style="margin-top:40px">' +
    "".join(f'<div class="pl"><b>{a}</b><span>{b}</span></div>' for a, b in plug) + '</div>'))
D.append(dia(8, "staal", '''<span class="stap">Het resultaat</span><h2>Bert werkt in VWE. De website volgt vanzelf.</h2>
<p class="lead">Een auto komt met foto's op de site te staan. Wordt hij verkocht, dan <b>verandert de status mee</b>.</p>'''))
punten = ["Auto's en foto's", "Teksten en openingstijden", "Autobeurzen", "Blog", "Instellingen per plugin"]
D.append(dia(9, "zand", '<span class="stap">Zelf in de hand</span><h2>Wat Bert zelf beheert</h2><ul class="lijst">' +
    "".join(f'<li><span class="vak">{CHECK}</span><span>{p}</span></li>' for p in punten) + '</ul>', "Bewaar deze dia"))
D.append(dia(10, "", '''<h2>Staat uw aanbod ook los van uw site?<span class="cur"></span></h2>
<p class="lead">Bekijk de hele case, met alle schermen van oud en nieuw.</p>
<div class="url">riddersoft.nl/cases/bertvosautos</div>'''))
open(OUT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>{"".join(D)}</body></html>')
