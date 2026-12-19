"""RidderSoft LinkedIn-carrousel: herroepingsknop. 10 dia's, 1080x1350.
Gebruik: python3 build.py <map-met-node_modules> <uit.html>"""
import sys, base64
NM, OUT = sys.argv[1], sys.argv[2]

def f(pkg, file):
    return base64.b64encode(open(f"{NM}/node_modules/@fontsource/{pkg}/files/{file}", "rb").read()).decode()

FONTS = [("Bricolage", 600, "bricolage-grotesque", "bricolage-grotesque-latin-600-normal.woff2"),
         ("Schibsted", 400, "schibsted-grotesk", "schibsted-grotesk-latin-400-normal.woff2"),
         ("Schibsted", 500, "schibsted-grotesk", "schibsted-grotesk-latin-500-normal.woff2"),
         ("Schibsted", 600, "schibsted-grotesk", "schibsted-grotesk-latin-600-normal.woff2"),
         ("Plex", 400, "ibm-plex-sans", "ibm-plex-sans-latin-400-normal.woff2")]
FACE = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{f(p, fl)}) format('woff2')}}" for n, w, p, fl in FONTS)

SHIELD = "M96 16 L24 40 V112 C24 160 62 194 110 208 C158 194 196 160 196 112 V40 L124 16"
R = "M72.45 140L65.79 140L65.79 70.16L88.57 70.16Q95.98 70.16 100.99 72.85Q106.01 75.55 108.56 80.28Q111.12 85.02 111.12 91.20Q111.12 97.30 108.56 101.98Q106.01 106.67 101.04 109.30Q99.63 110.05 98.04 110.56L114.02 140L106.34 140L91.20 111.83Q89.93 111.92 88.62 111.92L72.45 111.92L72.45 140M72.45 76.11L72.45 105.92L88.34 105.92Q93.77 105.92 97.34 104.09Q100.90 102.27 102.70 98.96Q104.51 95.66 104.51 91.20Q104.51 86.61 102.70 83.23Q100.90 79.86 97.31 77.98Q93.73 76.11 88.29 76.11"
S = "M135.91 141.17Q128.78 141.17 123.48 138.80Q118.19 136.44 115.16 132.20Q112.14 127.95 111.77 122.33L118.56 122.33Q118.94 126.50 121.30 129.34Q123.67 132.17 127.49 133.65Q131.31 135.13 135.91 135.13Q141.11 135.13 145.12 133.39Q149.13 131.66 151.42 128.54Q153.72 125.42 153.72 121.30Q153.72 117.83 151.91 115.46Q150.11 113.09 146.85 111.45Q143.59 109.81 139.19 108.55L130.94 106.16Q122.59 103.72 118.09 99.31Q113.59 94.91 113.59 88.30Q113.59 82.63 116.62 78.31Q119.64 74 124.84 71.59Q130.05 69.17 136.52 69.17Q143.13 69.17 148.16 71.61Q153.20 74.05 156.13 78.22Q159.06 82.39 159.30 87.73L152.78 87.73Q152.17 81.92 147.67 78.55Q143.17 75.17 136.33 75.17Q131.55 75.17 127.89 76.84Q124.23 78.50 122.17 81.38Q120.11 84.27 120.11 88.02Q120.11 91.63 122.15 94.04Q124.19 96.45 127.38 98Q130.56 99.55 133.89 100.53L141.20 102.64Q144.58 103.58 147.95 105.03Q151.33 106.48 154.09 108.66Q156.86 110.84 158.55 113.96Q160.23 117.08 160.23 121.39Q160.23 127.02 157.33 131.52Q154.42 136.02 148.96 138.59Q143.50 141.17 135.91 141.17"
LOGO = f'<svg viewBox="0 0 220 220" class="logo"><path d="{SHIELD}" fill="none" stroke="#4E5D6E" stroke-width="9"/><rect x="104" y="0" width="12" height="34" fill="#2F6FE4"/><path d="{R}" fill="#16181C"/><path d="{S}" fill="#4E5D6E"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" class="chk"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#2F6FE4" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CSS = """
@page{size:1080px 1350px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Schibsted';color:#16181C;-webkit-print-color-adjust:exact;print-color-adjust:exact}
section{width:1080px;height:1350px;position:relative;overflow:hidden;page-break-after:always;padding:84px 84px 0;background:#fff}
section.staal{background:#F1F4F7} section.zand{background:#F7F3EC} section.mist{background:#E9EEF3}
.top{display:flex;align-items:center;justify-content:space-between;height:64px}
.merk{display:flex;align-items:center;gap:18px}
.logo{width:60px;height:60px}
.wm{font-family:'Plex';font-size:25px;letter-spacing:.32em;text-transform:uppercase}
.wm span{color:#4E5D6E}
.nr{font-size:30px;font-weight:500;color:#4E5D6E;font-variant-numeric:tabular-nums}
h1,h2{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em}
h1{font-size:112px;line-height:1.02;margin-top:96px}
h2{font-size:84px;line-height:1.06;margin-top:84px}
.cur{display:inline-block;width:12px;height:.82em;background:#2F6FE4;margin-left:14px;vertical-align:-.06em}
p.lead{font-size:44px;line-height:1.32;color:#4E5D6E;margin-top:36px;max-width:860px}
p.lead b{color:#16181C;font-weight:500}
.klein{font-size:30px;line-height:1.35;color:#4E5D6E;margin-top:28px}
.stap{display:inline-block;font-size:32px;font-weight:500;color:#A7492A;margin-top:84px}
.stap + h2{margin-top:18px}
.voet{position:absolute;left:84px;right:84px;bottom:64px;display:flex;align-items:center;gap:28px;font-size:28px;color:#4E5D6E}
.lijn{flex:1;height:3px;background:#D9E0E8;position:relative}
.lijn i{position:absolute;left:0;top:0;height:3px;background:#2F6FE4}
.lijn i:after{content:'';position:absolute;right:-6px;top:-5px;width:13px;height:13px;border-radius:50%;background:#2F6FE4}
.veeg{font-weight:500;color:#16181C}
.kaart{background:#fff;border-radius:24px;box-shadow:0 1px 2px rgba(41,48,61,.04),0 24px 56px -28px rgba(41,48,61,.28);padding:40px 44px;margin-top:64px;font-size:32px}
section:not(.staal):not(.zand):not(.mist) .kaart{background:#F1F4F7;box-shadow:none}
.pil{display:inline-flex;align-items:center;gap:14px;background:#16181C;color:#fff;border-radius:999px;height:84px;padding:0 44px;font-size:34px;font-weight:500}
.rij{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:22px 0;border-bottom:2px solid #E3E8EE}
.rij:last-child{border-bottom:0;padding-bottom:0} .rij:first-child{padding-top:0}
.grijs{color:#4E5D6E} .mid{font-weight:500}
.veld{border:2px solid #C9D2DC;border-radius:16px;padding:18px 24px;margin-top:10px;background:#fff}
.lbl{font-size:28px;color:#4E5D6E;margin-top:22px} .lbl:first-child{margin-top:0}
.vak{width:38px;height:38px;border-radius:10px;border:2.5px solid #2F6FE4;display:inline-flex;align-items:center;justify-content:center;flex:none}
.vak.leeg{border-color:#C9D2DC}
.chk{width:28px;height:28px}
.label{display:inline-block;border-radius:999px;padding:8px 22px;font-size:28px;font-weight:500;background:#E4ECFB;color:#1F55BD}
.label.warm{background:#F6E6DC;color:#A7492A}
.lijst{margin-top:56px;list-style:none}
.lijst li{display:flex;gap:26px;align-items:flex-start;font-size:40px;line-height:1.28;padding:26px 0;border-bottom:2px solid #DDE3EA}
.lijst li:last-child{border-bottom:0}
.lijst .vak{margin-top:6px;width:44px;height:44px;background:#fff}
.lijst .chk{width:32px;height:32px}
.prijs{font-family:'Bricolage';font-weight:600;font-size:96px;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.door{font-size:52px;color:#4E5D6E;text-decoration:line-through;text-decoration-color:#A7492A;text-decoration-thickness:4px;font-variant-numeric:tabular-nums}
.url{font-family:'Bricolage';font-weight:600;font-size:54px;letter-spacing:-.02em;margin-top:56px;border-bottom:6px solid #EE8A3C;display:inline-block;padding-bottom:8px}
"""

N = 10
def dia(i, klas, inhoud, veeg="Veeg verder"):
    pct = round(i / N * 100)
    v = f'<span class="veeg">{veeg} →</span>' if i < N else '<span>plugin.riddersoft.nl</span>'
    return (f'<section class="{klas}"><div class="top"><div class="merk">{LOGO}<span class="wm">Ridder<span>soft</span></span></div>'
            f'<span class="nr">{i}/{N}</span></div>{inhoud}'
            f'<div class="voet"><div class="lijn"><i style="width:{pct}%"></i></div>{v}</div></section>')

D = []
D.append(dia(1, "", f'''<h1>Heeft uw webshop al een herroepings&shy;knop?<span class="cur"></span></h1>
<p class="lead">Verplicht sinds <b>19 juni 2026</b>. Dit moet er op uw webshop staan.</p>
<div style="margin-top:72px"><span class="pil">Mijn aankoop ongedaan maken</span></div>'''))
D.append(dia(2, "staal", '''<h2>Annuleren moet net zo makkelijk zijn als bestellen</h2>
<p class="lead">Uw klant had al <b>14 dagen bedenktijd</b>. Nieuw is dat hij die online moet kunnen gebruiken met een knop, zonder te zoeken naar een formulier of e-mailadres.</p>
<p class="klein">Basis: EU-richtlijn 2023/2673, geldt ook in Nederland.</p>'''))
D.append(dia(3, "", f'''<span class="stap">Onderdeel 1 van 4</span><h2>Een knop die de klant vindt</h2>
<p class="lead">Goed zichtbaar tijdens de hele bedenktijd. Bijvoorbeeld onder <b>Mijn account</b> en in de <b>bestelmail</b>.</p>
<div class="kaart"><div class="rij"><span class="mid">Mijn account</span><span class="grijs">Bestellingen</span></div>
<div class="rij"><span>Bestelling 1042</span><span class="pil" style="height:68px;font-size:28px;padding:0 30px">Aankoop ongedaan maken</span></div></div>'''))
D.append(dia(4, "zand", f'''<span class="stap">Onderdeel 2 van 4</span><h2>Een korte stap, geen zoektocht</h2>
<p class="lead">De klant geeft aan om welke <b>bestelling</b> en welke <b>producten</b> het gaat. Meer niet.</p>
<div class="kaart"><div class="lbl">Bestelnummer</div><div class="veld">1042</div>
<div class="lbl">Wat stuurt u terug?</div>
<div class="rij" style="justify-content:flex-start;margin-top:14px"><span class="vak">{CHECK}</span><span>Product A</span></div>
<div class="rij" style="justify-content:flex-start"><span class="vak leeg"></span><span>Product B</span></div></div>'''))
D.append(dia(5, "", f'''<span class="stap">Onderdeel 3 van 4</span><h2>Een bevestiging met datum en tijd</h2>
<p class="lead">De klant krijgt direct bericht dat zijn herroeping is <b>ontvangen</b>. Zo staat het moment voor beide kanten vast.</p>
<div class="kaart"><div class="rij" style="justify-content:flex-start"><span class="vak">{CHECK}</span><span class="mid">Uw herroeping is ontvangen</span></div>
<div class="rij"><span class="grijs">Ontvangen op</span><span style="font-variant-numeric:tabular-nums">datum en tijdstip</span></div></div>'''))
D.append(dia(6, "mist", '''<span class="stap">Onderdeel 4 van 4</span><h2>Een overzicht voor uzelf</h2>
<p class="lead">U ziet in één lijst welke herroepingen binnen zijn. Zo betaalt u <b>op tijd terug</b>.</p>
<div class="kaart"><div class="rij"><span class="grijs">Bestelling</span><span class="grijs">Status</span></div>
<div class="rij"><span>1042</span><span class="label warm">Terugbetalen</span></div>
<div class="rij"><span>1038</span><span class="label">Afgehandeld</span></div></div>'''))
D.append(dia(7, "", '''<h2>Niet elk product heeft de knop nodig</h2>
<p class="lead">Producten <b>zonder herroepingsrecht</b> vallen erbuiten. Denk aan <b>maatwerk</b> of bederfelijke waar.</p>
<div class="kaart"><div class="rij"><span>Product uit voorraad</span><span class="label">Knop nodig</span></div>
<div class="rij"><span>Op maat gemaakt</span><span class="label warm">Uitgezonderd</span></div></div>'''))
D.append(dia(8, "zand", '''<h2>Let ook op uw van&#8209;prijzen</h2>
<p class="lead">Geeft u korting? Vergelijk dan met de <b>laagste prijs van de afgelopen 30 dagen</b>. Een doorgestreepte prijs die u nooit vroeg, mag niet.</p>
<div class="kaart" style="display:flex;align-items:baseline;gap:36px"><span class="door">€ 129</span><span class="prijs">€ 99</span></div>
<p class="klein">Voorbeeldbedragen.</p>'''))
punten = ["Knop zichtbaar in Mijn account en in de bestelmail", "Korte stap: welke bestelling, welke producten",
          "Bevestiging met datum en tijd", "Overzicht zodat u op tijd terugbetaalt",
          "Maatwerk en bederfelijke waar uitgezonderd", "Van-prijs is de laagste prijs van 30 dagen"]
D.append(dia(9, "staal", '<h2>Uw checklist</h2><ul class="lijst">' + "".join(f'<li><span class="vak">{CHECK}</span><span>{p}</span></li>' for p in punten) + '</ul>', "Bewaar deze dia"))
D.append(dia(10, "", '''<h2>Gratis geregeld in WooCommerce<span class="cur"></span></h2>
<p class="lead">Onze plugin <b>Webshopwet</b> maakt de pagina "Mijn aankoop ongedaan maken" voor u aan, met bevestiging, overzicht en de laagste prijs van 30 dagen.</p>
<div class="url">plugin.riddersoft.nl/webshopwet</div>
<p class="klein" style="margin-top:44px">Webshopwet is een hulpmiddel en geen juridisch advies.</p>'''))

open(OUT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>{"".join(D)}</body></html>')
