"""RidderSoft-carrousel "In de maak": Stomphorst Truckservice en PG Auto's, voor en na. 8 dia's, 1080x1350.
Gebruik: python3 build.py <map met node_modules/@fontsource> <uitvoermap> [zonder-namen]
Met zonder-namen: 5 dia's zonder bedrijfsnamen en logo's, en dus zonder voor en na.
De huidige websites komen in schermen/voor-stomphorst.jpg en schermen/voor-pg.jpg (telefoonformaat).
Ontbreekt er een, dan staat er een grijs vak op die dia en is de carrousel nog niet te plaatsen."""
import sys, os, base64, subprocess
NM, UIT = sys.argv[1], sys.argv[2]
HIER = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(UIT, "carrousel.html")
exec(open(os.path.join(HIER, "..", "herroepingsknop", "build.py")).read().split("\nN = 10")[0].replace("NM, OUT = sys.argv[1], sys.argv[2]", ""))
ANON = "zonder-namen" in sys.argv[3:]
N = 5 if ANON else 8

def img(naam):
    return "data:image/jpeg;base64," + base64.b64encode(open(f"{HIER}/schermen/{naam}.jpg", "rb").read()).decode()

CSS += """
section{padding-top:64px}
h1{font-size:104px;margin-top:52px} h2{font-size:76px;margin-top:52px;text-wrap:balance}
p.t{font-size:38px;line-height:1.32;color:#4E5D6E;margin-top:22px;max-width:900px}
.donker{background:#14181D;color:#fff}.donker p.t,.donker .nr,.donker .voet,.donker .wm span{color:#B7C2CE}.donker .veeg{color:#fff}
.donker .lijn{background:#3A444F}.donker .logo path{stroke:#B7C2CE}.donker .logo path+rect+path{fill:#fff;stroke:none}.donker .logo path:last-child{fill:#B7C2CE;stroke:none}
.tel{position:absolute;border-radius:46px;border:10px solid #16181C;overflow:hidden;background:#16181C}
.tel.wit{background:#fff}
.tel img{display:block;width:100%}
.donker .tel{border-color:#39424C}
.bij{position:absolute;font-size:34px;font-weight:600}
.leeg{display:flex;align-items:center;justify-content:center;text-align:center;font-size:34px;line-height:1.35;color:#4E5D6E;background:#DDE3EA;height:100%}
.kader{position:absolute;overflow:hidden;border-radius:20px}.kader img{display:block;width:100%}
.voet{z-index:3}
"""

def dia(i, klas, inhoud, veeg="Veeg verder"):
    v = f'<span class="veeg">{veeg} →</span>' if i < N else '<span class="veeg">riddersoft.nl</span>'
    return (f'<section class="{klas}"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div>'
            f'<span class="nr">{i}/{N}</span></div>{inhoud}<div class="voet"><div class="lijn"><i style="width:{round(i/N*100)}%"></i></div>{v}</div></section>')

def tel(naam, x, y, w, h, extra=""):
    pad = f"{HIER}/schermen/{naam}.jpg"
    binnen = f'<img src="{img(naam)}" style="{extra}">' if os.path.exists(pad) else '<div class="leeg">Beeld van de<br>huidige website<br>volgt</div>'
    return f'<div class="tel{" wit" if naam == "pg-home" else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{binnen}</div>'

def voorna(i, klas, titel, tekst, oud, nieuw):
    return dia(i, klas, f'<h2>{titel}</h2><p class="t">{tekst}</p>'
        f'<span class="bij" style="left:150px;top:390px">Nu online</span><span class="bij" style="left:588px;top:390px">In de maak</span>'
        + tel(oud, 138, 448, 366, 769) + tel(nieuw, 576, 448, 366, 769))

D = [
  dia(1, "staal", '<h1 style="font-size:92px;margin-top:44px">Twee nieuwe websites.<br>Nog niet live.<span class="cur"></span></h1>'
      + tel("stomphorst-home", 138, 448, 366, 769) + tel("pg-home", 576, 448, 366, 769), "Kijk vast mee"),
  voorna(2, "", "Stomphorst Truckservice", "Reparatie en onderdelen voor Ginaf en DAF.", "voor-stomphorst", "stomphorst-home"),
  dia(3, "donker", '<h2>De site vraagt eerst wat er aan de hand is</h2><p class="t">Hangt de truck scheef of lekt er een cilinder? Eén tik en u bent waar u moet zijn.</p>'
      + tel("stomphorst-hulp", 270, 490, 540, 740)),
  dia(4, "zand", '<h2>Onderdeel zoeken? Wijs het aan op de truck</h2><p class="t">Door ons getekend in 3D. Tik op cabine, motor of remmen en u ziet wat er te koop is.</p>'
      f'<div class="kader" style="left:84px;top:510px;width:912px;height:640px"><img src="{img("stomphorst-truck")}" style="margin-top:-520px"></div>'),
  voorna(5, "", "PG Auto's", "Volvo-specialist in Papendrecht, sinds 2003.", "voor-pg", "pg-home"),
  dia(6, "donker", '<h2>Eerst een lijn. Dan een Volvo.</h2><p class="t">De lijn uit het logo gaat aan als licht en wordt het dak van een echte auto uit de voorraad.</p>'
      f'<div class="kader" style="left:84px;top:440px;width:912px;height:385px"><img src="{img("pg-lijn")}"></div>'
      f'<div class="kader" style="left:84px;top:845px;width:912px;height:385px"><img src="{img("pg-auto")}"></div>'),
  dia(7, "mist", '<h2>In de werkplaats gaat een Volvo uit elkaar</h2><p class="t">Kies onderhoud, airco of banden en u ziet welk deel van de auto erbij hoort.</p>'
      f'<div class="kader" style="left:84px;top:480px;width:912px;height:750px"><img src="{img("pg-volvo")}" style="margin-top:-172px"></div>'),
  dia(8, "staal", '<h1 style="font-size:96px">Welke wilt u als eerste live zien?<span class="cur"></span></h1><p class="lead">Zet het in de reacties: de truck of de Volvo.</p>'
      + tel("stomphorst-home", 84, 660, 440, 570) + tel("pg-home", 556, 660, 440, 570)),
]
if ANON:
    # koptekst met logo en onderbalk met naam vallen buiten beeld
    schoon = lambda y, h: tel("stomphorst-home", 84, y, 440, h, "margin-top:-82px") + tel("pg-home", 556, y, 440, h, "margin-top:-82px")
    D = [
      dia(1, "staal", '<h1 style="font-size:92px;margin-top:44px">Twee nieuwe websites.<br>Nog niet live.<span class="cur"></span></h1>'
          '<p class="t">De ene is voor een truckspecialist, de andere voor een Volvo-specialist.</p>' + schoon(640, 470), "Kijk vast mee"),
      dia(2, "donker", '<h2>De site vraagt eerst wat er aan de hand is</h2><p class="t">Hangt de truck scheef of lekt er een cilinder? Eén tik en u bent waar u moet zijn.</p>'
          + tel("stomphorst-hulp", 220, 490, 640, 740, "margin-top:-116px")),
      dia(3, "donker", '<h2>Eerst een lijn. Dan een Volvo.</h2><p class="t">De lijn uit het logo gaat aan als licht en wordt het dak van een echte auto uit de voorraad.</p>'
          f'<div class="kader" style="left:84px;top:440px;width:912px;height:385px"><img src="{img("pg-lijn")}"></div>'
          f'<div class="kader" style="left:84px;top:845px;width:912px;height:385px"><img src="{img("pg-auto")}"></div>'),
      dia(4, "mist", '<h2>In de werkplaats gaat een Volvo uit elkaar</h2><p class="t">Kies onderhoud, airco of banden en u ziet welk deel van de auto erbij hoort.</p>'
          f'<div class="kader" style="left:84px;top:480px;width:912px;height:750px"><img src="{img("pg-volvo")}" style="margin-top:-172px"></div>'),
      dia(5, "staal", '<h1 style="font-size:96px">Welke wilt u als eerste live zien?<span class="cur"></span></h1><p class="lead">Zet het in de reacties: de truck of de Volvo.</p>' + schoon(700, 470)),
    ]
open(OUT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>{"".join(D)}</body></html>')
