"""RidderSoft LinkedIn-carrousel: een website is net een huis. 11 dia's, 1080x1350.
Gebruik: python3 build_huis.py <map met node_modules/@fontsource> <riddersoft-repo> <uit.html>
Gebruikt de kop van riddersoft/herroepingsknop/build.py (lettertypen, logo, css)."""
import sys, os, base64
NM, SITE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
basis = os.environ.get("BASIS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "herroepingsknop", "build.py")
kop = open(basis).read().split("\nN = 10")[0].replace("NM, OUT = sys.argv[1], sys.argv[2]", "")
exec(kop)
villa = base64.b64encode(open(f"{SITE}/public/img/huis/villa-website-als-huis.jpg","rb").read()).decode()
CSS += """
.villa{position:absolute;left:0;right:0;bottom:120px;height:640px;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 16%,#000 90%,transparent 100%)}
.villa img{width:100%;height:100%;object-fit:cover}
.laag{display:inline-block;border-radius:999px;padding:10px 26px;font-size:30px;font-weight:500;margin-top:56px}
.boven{background:#E4ECFB;color:#1F55BD}.onder{background:#F6E6DC;color:#A7492A}
.groot{font-family:'Bricolage';font-weight:600;font-size:260px;letter-spacing:-.03em;line-height:1;color:#D9E0E8;position:absolute;right:84px;bottom:150px;font-variant-numeric:tabular-nums}
section.zand .groot{color:#E9DFCF} section.staal .groot,section.mist .groot{color:#D3DCE6}
"""
N = 11
def dia(i, klas, inhoud, veeg="Veeg verder"):
    pct = round(i / N * 100)
    v = f'<span class="veeg">{veeg} →</span>' if i < N else '<span>riddersoft.nl</span>'
    return (f'<section class="{klas}"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div>'
            f'<span class="nr">{i}/{N}</span></div>{inhoud}'
            f'<div class="voet"><div class="lijn"><i style="width:{pct}%"></i></div>{v}</div></section>')
D = []
D.append(dia(1, "", f'''<h1 style="font-size:104px;margin-top:70px">Een website is net een huis<span class="cur"></span></h1>
<p class="lead">Wat u ziet is de gevel. Het echte werk zit eronder.</p>
<div class="villa"><img src="data:image/jpeg;base64,{villa}"></div>'''))
D.append(dia(2, "staal", '''<h2>Een mooie gevel levert nog geen aanvraag op</h2>
<p class="lead">Of een website werkt, hangt af van wat de bezoeker <b>niet</b> ziet. Een huis in zeven onderdelen, van gevel tot archief.</p>'''))
delen = [("Gevel","Ontwerp en teksten. Dit is wat uw bezoeker ziet.","boven",""),
         ("Slot","Beveiliging en inloggen. Wie mag erin, en wie niet.","boven","zand"),
         ("Brievenbus","Formulieren. Hier valt de aanvraag binnen.","boven",""),
         ("Fundering","Hosting en snelheid. Hier staat alles op.","onder","mist"),
         ("Leidingen","Koppelingen met uw software, zoals uw CMS en CRM.","onder",""),
         ("Kluis","Back-ups. Voor als er iets misgaat.","onder","zand"),
         ("Archief","De database met uw klantgegevens.","onder","")]
for n,(naam,tekst,laag,klas) in enumerate(delen,1):
    tag = "Boven de grond" if laag=="boven" else "Onder de grond"
    D.append(dia(n+2, klas, f'''<span class="stap">Onderdeel {n} van 7</span><h2 style="font-size:120px">{naam}</h2>
<p class="lead">{tekst}</p><span class="laag {laag}">{tag}</span><div class="groot">{n}</div>'''))
D.append(dia(10, "staal", '<h2>Het hele huis</h2><ul class="lijst" style="margin-top:40px">' + "".join(
    f'<li style="padding:20px 0;font-size:38px"><span class="vak">{CHECK}</span><span><b style="font-weight:500">{a}</b>: {b}</span></li>' for a,b in
    [("Gevel","ontwerp en teksten"),("Slot","beveiliging en inloggen"),("Brievenbus","formulieren"),("Fundering","hosting en snelheid"),
     ("Leidingen","koppelingen met uw software"),("Kluis","back-ups"),("Archief","database met klantgegevens")]) + '</ul>', "Bewaar deze dia"))
D.append(dia(11, "", '''<h2>Hoe staat uw huis erbij?<span class="cur"></span></h2>
<p class="lead">De <b>gratis aanvraag-scan</b> laat het zien. Binnen 48 uur krijgt u een kort rapport met wat beter kan.</p>
<div class="url">riddersoft.nl/aanvraag-scan</div>'''))
open(OUT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>{"".join(D)}</body></html>')
