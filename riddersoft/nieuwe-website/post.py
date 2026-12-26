"""Carrousel 'Wie moest u ook alweer terugbellen?' 6 dia's van 1080x1350. Gebruik: python3 post.py <map met node_modules> <uit.html>"""
import sys
from basis import *
NM, UIT = sys.argv[1], sys.argv[2]
CSS = BASIS + """
body{overflow:visible}
section{position:relative;width:1080px;height:1350px;overflow:hidden;background:#fff}
.merk{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:18px;font-size:24px}.merk svg{width:58px;height:58px}
.nr{position:absolute;right:80px;top:84px;font-size:28px;color:#4E5D6E;font-variant-numeric:tabular-nums}
h1{position:absolute;left:80px;right:80px;top:180px;font:600 100px/1.03 'Bricolage';letter-spacing:-.02em}
h2{position:absolute;left:80px;right:80px;top:176px;font:600 84px/1.05 'Bricolage';letter-spacing:-.02em}
.sub{position:absolute;left:80px;right:80px;font-size:41px;letter-spacing:-.005em;line-height:1.32;color:#4E5D6E}
.tel{position:absolute;background:#16181C;border-radius:72px;padding:16px}.tel>div{position:relative;width:100%;height:100%;background:#fff;border-radius:58px;overflow:hidden}
.lab{font-size:30px;color:#4E5D6E}
.verder{position:absolute;right:80px;bottom:64px;font-size:32px;font-weight:500;display:flex;gap:12px;align-items:center}
.cur{display:inline-block;background:#2F6FE4}
.brief{font-family:'Caveat';font-weight:600;color:#26324a;background:#F6E3A8;position:absolute}
"""
PLL = '<svg viewBox="0 0 24 24" width="40" height="40"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="#2F6FE4" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def dia(n, kleur, h, body, tag="h2"):
    v = f'<div class="verder">{"Swipe" if n==1 else ""}{PLL}</div>' if n < 6 else ""
    return f'<section style="background:{kleur}"><div class="merk">{logo("lg")}{WM}</div><div class="nr">{n}/6</div><{tag}>{h}</{tag}>{body}{v}</section>'
muis = lambda x, y: f'<div class="abs" style="left:{x}px;top:{y}px;transform:scale(1.25);transform-origin:0 0">{PIJL}</div>'
D = []
D.append(dia(1, "#F1F4F7", "Wie moest u ook alweer terugbellen?", f"""
<div class="sub" style="top:412px">Een compleet nieuwe website met CRM<br>onthoudt het voor u</div>
<div class="brief schaduw" style="left:230px;top:600px;width:600px;height:540px;transform:rotate(-5deg);padding:54px 56px;font-size:104px;line-height:1.08">
Terugbellen!<br><span style="position:relative">06 1<span style="filter:blur(7px);opacity:.55">2 48 7</span></span><br><span style="font-size:74px">ging over de<br>nieuwe ...?</span>
<div class="abs" style="left:215px;top:-34px;width:180px;height:62px;background:rgba(255,255,255,.72);transform:rotate(3deg)"></div>
<div class="abs" style="right:40px;bottom:26px;width:180px;height:170px;border:15px solid rgba(120,78,40,.2);border-radius:50%"></div></div>""", "h1"))
D.append(dia(2, "#F7F3EC", "Verkopen terwijl<br>u iets anders doet", f"""
<div class="sub" style="top:376px">Een webshop op maat, met online betalen.<br>De prijs weet u vooraf</div>
<div class="tel schaduw" style="left:250px;top:560px;width:580px;height:900px"><div>
<div class="abs kop" style="left:36px;top:48px;font-size:50px">Winkelmand</div><div class="abs" style="right:36px;top:46px">{mand(58)}</div>
<div class="abs" style="left:36px;top:142px;width:200px;height:200px;border-radius:22px;overflow:hidden">{foto(2)}</div>
<div class="abs kop" style="left:264px;top:170px;font-size:42px">Uw product</div><div class="abs lab" style="left:264px;top:230px;font-size:34px">Aantal: 1</div>
<div class="abs knop" style="left:36px;right:36px;top:388px;height:104px;font-size:42px;background:#2F6FE4">Online betalen</div></div></div>
<div class="abs schaduw" style="left:80px;top:1130px;width:640px;height:150px;background:#fff;border-radius:32px;display:flex;align-items:center;gap:26px;padding:0 34px"><div style="width:84px;height:84px;border-radius:50%;background:#DCE7FB;display:flex;align-items:center;justify-content:center">{check(s=52)}</div><div><div class="kop" style="font-size:42px">Nieuwe bestelling</div><div class="lab" style="font-size:32px">Betaald</div></div></div>"""))
D.append(dia(3, "#F1F4F7", "Nieuwe foto?<br>Die zet u er zelf op", f"""
<div class="sub" style="top:376px">In uw CMS past u teksten en foto's aan,<br>zonder kosten per wijziging</div>
<div class="abs schaduw" style="left:80px;top:570px;width:920px;height:640px;background:#fff;border-radius:32px"><div class="abs kop" style="left:44px;top:38px;font-size:46px">Pagina bewerken</div><div class="abs pil" style="right:44px;top:34px;height:66px;padding:0 28px;font-size:32px;background:#F7F3EC;color:#A7492A">Concept</div>
<div class="abs lab" style="left:44px;top:132px">Titel</div><div class="abs kop" style="left:44px;right:44px;top:176px;height:88px;border:3px solid #C9D2DC;border-radius:18px;font-size:40px;line-height:80px;padding:0 24px">Welkom in de winkel<span class="cur" style="width:5px;height:44px;vertical-align:-8px;margin-left:5px"></span></div>
<div class="abs lab" style="left:44px;top:296px">Foto</div><div class="abs" style="left:44px;top:340px;width:470px;height:250px;border:4px dashed #9FB0C3;border-radius:20px;background:#F1F4F7"></div>
<div class="abs knop" style="right:44px;top:486px;width:300px;height:104px;font-size:42px">Zet live</div></div>
<div class="abs schaduw" style="left:100px;top:900px;width:470px;height:264px;border:7px solid #2F6FE4;border-radius:18px;overflow:hidden;transform:rotate(-4deg)">{foto(0)}</div>{muis(500,1100)}"""))
tab = lambda x, a=0: f'<span style="padding-bottom:18px;{"color:#16181C;border-bottom:7px solid #2F6FE4" if a else ""}">{x}</span>'
D.append(dia(4, "#F7F3EC", "Elke aanvraag krijgt een vaste plek", f"""
<div class="sub" style="top:376px">Uw CRM bewaart offertes, afspraken<br>en notities, en herinnert u aan terugbellen</div>
<div class="abs schaduw" style="left:80px;top:570px;width:920px;height:600px;background:#fff;border-radius:32px;padding:48px"><div style="display:flex;gap:28px;align-items:center"><div class="kop" style="width:112px;height:112px;border-radius:50%;background:#F7F3EC;color:#A7492A;display:flex;align-items:center;justify-content:center;font-size:54px">V</div><div><div class="kop" style="font-size:56px">Voorbeeldklant</div><div class="lab" style="font-size:34px">Nieuwe aanvraag via uw website</div></div></div>
<div style="display:flex;justify-content:space-between;margin-top:42px;font-size:36px;font-weight:500;color:#4E5D6E;border-bottom:3px solid #E3E8EE">{tab("Gegevens",1)}{tab("Offertes")}{tab("Afspraken")}{tab("Notities")}</div>
<div style="background:#F1F4F7;border-radius:20px;padding:26px 30px;font-size:40px;margin-top:34px">Kunt u mij terugbellen?</div>
<div class="pil kop" style="background:#EE8A3C;height:106px;padding:0 42px;font-size:46px;margin-top:32px">Vandaag terugbellen</div></div>
"""))
R = "".join(f'<div style="display:flex;gap:24px;align-items:center;font-size:42px;font-weight:500;padding:19px 0">{check(s=52)}{x}</div>' for x in ["Vaste prijs vooraf", "12 maanden gratis herstel", "Direct contact met wie het bouwt"])
D.append(dia(5, "#FFFFFF", "U weet vooraf<br>wat het kost", f"""
<div class="sub" style="top:376px">Een compleet nieuwe website,<br>eenmalig en exclusief btw</div>
<div class="abs kop" style="left:72px;top:520px;font-size:250px;line-height:1;letter-spacing:-.04em;white-space:nowrap"><span style="font-size:76px;letter-spacing:-.01em;color:#4E5D6E;vertical-align:.2em;margin-right:22px">vanaf</span>€995</div>
<div class="abs" style="left:315px;top:778px;width:560px;height:14px;border-radius:7px;background:#EE8A3C"></div>
<div class="abs" style="left:80px;top:842px">{R}</div>
<div class="sub" style="top:1132px;font-size:34px;right:200px">Webshop en CRM: vaste prijs op maat<br>Hosting en onderhoud vanaf €49 per maand</div>"""))
D.append(dia(6, "#F1F4F7", "Wat moet uw nieuwe website kunnen?", f"""
<div class="sub" style="top:376px">Stuur Laurens een bericht. U krijgt binnen<br>1 werkdag antwoord</div>
<div class="abs schaduw" style="left:80px;top:580px;width:920px;height:300px;background:#fff;border-radius:32px;padding:50px;font-size:52px;line-height:1.35">Hallo Laurens, ik zoek<br>een website die... <span class="cur" style="width:9px;height:60px;vertical-align:-11px"></span></div>
<div class="abs kop" style="left:80px;top:966px;font-size:112px;white-space:nowrap">06 12 26 30 12</div>
<div class="abs" style="left:80px;top:1118px;font-size:46px;font-weight:500">riddersoft.nl</div><div class="abs" style="left:80px;top:1186px;font-size:46px;color:#4E5D6E">info@riddersoft.nl</div>"""))
open(UIT, "w").write(f'<!doctype html><html lang="nl"><meta charset="utf-8"><style>{face(NM)}{CSS}</style><body>{"".join(D)}</body></html>')
