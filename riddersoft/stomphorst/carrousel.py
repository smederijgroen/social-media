"""LinkedIn-carrousel over de app van Stomphorst Truckservice: 8 dia's van 1080x1350, plus de post 'laatste project' (post2).
Gebruik: python3 carrousel.py <map met node_modules/@fontsource> <uitmap>, daarna node carrousel.js <uitmap>"""
import base64, os, sys
NM, UIT = sys.argv[1], sys.argv[2]; HIER = os.path.dirname(os.path.abspath(__file__)); OUT = f"{UIT}/carrousel.html"
exec(open(f"{HIER}/../herroepingsknop/build.py").read().split("\nN = 10")[0].replace("NM, OUT = sys.argv[1], sys.argv[2]", ""))
N = 8
img = lambda p: "data:image/jpeg;base64," + base64.b64encode(open(f"{HIER}/{p}.jpg", "rb").read()).decode()
CSS += """
section{padding-top:64px;position:relative;overflow:hidden}
h1{font-size:100px;margin-top:52px} h2{font-size:80px;margin-top:52px;text-wrap:balance}
p.t{font-size:40px;line-height:1.32;color:#4E5D6E;margin-top:22px;max-width:900px}
.donker{background:#14181D;color:#fff}.donker p.t,.donker .nr,.donker .voet,.donker .wm span{color:#B7C2CE}.donker .veeg{color:#fff}
.donker .lijn{background:#3A444F}.donker .logo path{stroke:#B7C2CE}.donker .logo path+rect+path{fill:#fff;stroke:none}.donker .logo path:last-child{fill:#B7C2CE;stroke:none}
.tel{position:absolute;border-radius:46px;border:10px solid #16181C;overflow:hidden;background:#fff}.tel img{display:block;width:100%}.donker .tel{border-color:#39424C}
.bij{position:absolute;font-size:34px;font-weight:600;text-align:center}
.kader{position:absolute;overflow:hidden;border-radius:20px}.kader img{display:block;width:100%}
.voet{z-index:3}.top,h1,h2,p.t{position:relative;z-index:2}
.vol{position:absolute;left:0;width:1080px}
.punt{border-top:2px solid #C9D1DA;padding:30px 0;font-size:42px;line-height:1.3}.punt b{display:block;font-weight:600}.punt span{color:#4E5D6E;font-size:36px}
"""
def dia(i, klas, inhoud, veeg="Veeg verder"):
    v = f'<span class="veeg">{veeg} →</span>' if i < N else '<span class="veeg">riddersoft.nl</span>'
    return (f'<section class="{klas}"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div><span class="nr">{i}/{N}</span></div>'
            f'{inhoud}<div class="voet"><div class="lijn"><i style="width:{round(i/N*100)}%"></i></div>{v}</div></section>')
tel = lambda n, x, y, w, h, st="": f'<div class="tel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"><img src="{img("schermen/" + n)}" style="{st}"></div>'
kop = lambda k, t: f"<h2>{k}</h2><p class='t'>{t}</p>"
D = [
  dia(1, "staal", "<h1 style='font-size:92px;margin-top:44px'>Zelf een onderdeel op uw website zetten?<span class='cur'></span></h1><p class='t'>Bij Stomphorst kan dat nu, met een eigen app.</p>" + tel("app0", 290, 580, 500, 640), "Zo werkt het"),
  dia(2, "", kop("1. Foto kiezen", "In de app, op de telefoon. De foto wordt vanzelf kleiner gemaakt.") + tel("app2", 300, 460, 480, 780)),
  dia(3, "", kop("2. Naam en omschrijving", "Schrijven zoals u het aan de telefoon zou zeggen. Prijs en voorraad kunnen erbij.") + tel("tekst4", 300, 480, 480, 760)),
  dia(4, "", kop("3. Kijken en online zetten", "Eerst een voorbeeld van de echte pagina. Dan één knop.") + tel("voor", 300, 520, 480, 720)),
  dia(5, "zand", kop("4. Duits en Engels gaan vanzelf", "Eén keer invullen, en het onderdeel krijgt een pagina in drie talen.")
      + "".join(tel(n, x, 580, 296, 560) + f'<span class="bij" style="left:{x}px;width:296px;top:1158px">{t}</span>' for n, x, t in (("nl", 76, "Nederlands"), ("de", 392, "Deutsch"), ("en", 708, "English")))),
  dia(6, "donker", kop("De website eromheen", "Uitleg over HPVS en EVS, reparatie op locatie en alle onderdelen. Klanten vragen de prijs aan.") + f'<div class="kader" style="left:84px;top:500px;width:912px;height:576px"><img src="{img("schermen/pc0")}"></div>'),
  dia(7, "mist", "<h2>Wat nog meer in de app zit</h2><div style='margin-top:60px'>" + "".join(f'<div class="punt"><b>{a}</b><span>{b}</span></div>' for a, b in (
      ("Voorraad bijhouden", "Eén erbij of eraf met een tik."), ("Op verkocht zetten", "En weer te koop als dat nodig is."), ("Verwijderen zonder zorgen", "Terugzetten kan altijd."), ("Aanvragen van klanten", "Ze staan in dezelfde app."))) + "</div>"),
  dia(8, "staal", "<h1>Wat zou u zelf willen kunnen aanpassen?<span class='cur'></span></h1><p class='lead'>Zet het in de reacties. Wij bouwen graag een app die daarbij past.</p>" + tel("app1", 150, 760, 360, 460) + tel("online", 570, 760, 360, 460)),
]
post = (f'<section id="post2" class="staal" style="padding:0"><img class="vol" src="{img("beelden/vakantie-post")}" style="top:0;height:1350px"><div style="position:absolute;left:84px;right:60px;top:64px">'
        f'<div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div><h1 style="font-size:92px;margin-top:44px">Laatste project af.<br>Nu eerst vakantie.</h1></div></section>')
open(OUT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>{"".join(D)}{post}</body></html>')
