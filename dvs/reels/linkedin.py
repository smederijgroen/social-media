import os, asyncio
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); B='file://'+H+'/beeld/'; O=H+'/../../output/'; L='file://'+os.path.abspath(H+'/../../logos/dvs-logo-transparant-zwart.png'); F='file:///home/claude/werk/reel/ttf/'
CSS=f"""@font-face{{font-family:S;src:url({F}serif-500.ttf)}}@font-face{{font-family:S;font-style:italic;src:url({F}serif-500i.ttf)}}@font-face{{font-family:I;src:url({F}inter-500.ttf)}}
@page{{size:1080px 1350px;margin:0}}*{{margin:0;box-sizing:border-box}}body{{width:1080px;font-family:I;color:#181614}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:#f7f5f1;page-break-after:always;break-inside:avoid}}
.f img.p{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}.f::after{{content:'';position:absolute;inset:0;background:linear-gradient(transparent 48%,rgba(16,14,12,.78) 88%)}}
.f .t{{position:absolute;left:80px;right:80px;bottom:96px;color:#fffdf9;z-index:2}}h1{{font:500 98px/1 S;letter-spacing:-.01em}}h2{{font:500 84px/1.03 S}}i{{font-style:italic}}
.k{{font-size:25px;letter-spacing:.17em;margin-bottom:26px}}p{{font-size:37px;line-height:1.45;margin-top:34px}}.w{{padding:110px 90px}}.r{{width:90px;height:3px;background:#b08d57;margin:38px 0 0}}
.h img.p{{position:absolute;left:0;top:0;width:100%;height:760px;object-fit:cover}}.h .t{{position:absolute;left:90px;right:90px;top:820px}}.h p{{margin-top:24px;font-size:35px}}
table{{border-collapse:collapse;width:100%;margin-top:60px;font-size:36px}}td{{padding:26px 0;border-top:1px solid #cfc7ba;vertical-align:top;line-height:1.35}}td:first-child{{width:290px;color:#7b7166}}
.n{{position:absolute;right:80px;top:70px;font-size:24px;z-index:3}}.f .n{{color:#fffdf9;text-shadow:0 0 12px #0008}}.e{{text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center}}.e img{{height:380px;margin-bottom:60px}}"""
def foto(src,k,t,pos='50% 50%',h='h2'): return f'<div class="s f"><img class=p src="{B}{src}" style="object-position:{pos}"><div class=t><div class=k>{k}</div><{h}>{t}</{h}></div>'
def tekst(k,t,*p): return f'<div class="s w"><div class=k>{k}</div><h2>{t}</h2><div class=r></div>'+''.join(f'<p>{x}</p>' for x in p)
def half(src,t,p,pos='50% 50%'): return f'<div class="s h"><img class=p src="{B}{src}" style="object-position:{pos}"><div class=t><h2>{t}</h2><p>{p}</p></div>'
def tab(t,r): return f'<div class="s w"><div class=k>IN HET KORT</div><h2>{t}</h2><table>'+''.join(f'<tr><td>{a}<td>{b}' for a,b in r)+'</table>'
def eind(q): return f'<div class="s e w"><img src="{L}"><h2>{q}</h2><p>Op maat gemaakt en geplaatst,<br>door heel Nederland en België.</p><p>deurenvanstaal.com</p>'
D={'dvs-papendrecht-trapafsluiting':[
 foto('pap-dicht.jpg','PAPENDRECHT','Open trap, <i>minder tocht</i>','50% 40%','h1'),
 tekst('DE VRAAG','Warmte trekt weg <i>via het trapgat</i>','De bewoners wilden de warmte beneden houden en de tocht op de eerste verdieping stoppen.','Zonder dat de overloop donker of krap zou worden.'),
 half('pap-links.jpg','Links: <i>naar beneden</i>','De linkerdeur schuift opzij en geeft de trap naar beneden vrij.','50% 45%'),
 half('pap-rechts.jpg','Rechts: <i>naar boven</i>','De rechterdeur geeft toegang tot de trap naar boven. Een draaideur zou hier de overloop blokkeren.','50% 45%'),
 tekst('DE OPLOSSING','Eén vast paneel, <i>twee schuifdeuren</i>','Het vaste paneel staat precies tussen de twee trappen. De deuren schuiven er voor en achter langs.','De liggende roedes lopen over de volle breedte door. Dicht oogt het als één glazen wand.'),
 foto('pap-zij.jpg','HELDER GLAS','Daglicht uit het trappenhuis <i>blijft binnenkomen</i>','50% 60%'),
 tab('Trapafsluiting <i>Papendrecht</i>',[('Type','Dubbele schuifdeur met vast paneel'),('Kleur','RAL 9005 structuur'),('Glas','Helder gelaagd glas'),('Rail','Dubbele plafondrail met softclose, achter een afdeklijst'),('Greep','Lange staande grepen')]),
 eind('Een open trap <i>in uw project?</i>')],
'dvs-gouda-groene-schuifdeur':[
 foto('gouda-staand.jpg','GOUDA','Staal hoeft <i>niet zwart te zijn</i>','50% 62%','h1'),
 tekst('DE KEUZE','Kleur kiezen <i>vanuit de ruimte</i>','Bij stalen deuren wordt vaak automatisch voor zwart gekozen. Dat geeft een sterk contrast.','In deze woning paste een gedempt groen beter bij de zachte wandkleuren en de houten vloer.'),
 half('gouda-detail.jpg','Vier delen, <i>één lijn</i>','Twee schuifdeuren in het midden en aan elke kant een vast zijlicht. De liggende roede loopt overal op gelijke hoogte door.','50% 62%'),
 half('gouda-greep.jpg','Ook de grepen <i>in kleur</i>','Grepen, afdeklijst en deuren kregen dezelfde coating. Zo blijft er geen los onderdeel over dat aandacht trekt.','50% 56%'),
 tekst('IN GEBRUIK','Afsluiten <i>zonder draairuimte</i>','De deuren schuiven voor de zijlichten langs. Er gaat geen vloeroppervlak verloren en het meubilair kan blijven staan.','Softclose remt de deuren aan het eind af.'),
 foto('gouda-detail.jpg','HELDER GLAS','Twee kamers, <i>één zichtlijn tot in de tuin</i>','72% 60%'),
 tab('Schuifdeur <i>Gouda</i>',[('Type','Dubbele schuifdeur met twee zijlichten'),('Kleur','Gedempt groen'),('Glas','Helder glas'),('Rail','Met softclose, achter een afdeklijst in kleur'),('Plaatsing','December 2026')]),
 eind('Welke kleur vraagt <i>uw project?</i>')],
'dvs-hal-schuifdeur-balustrade':[
 foto('hal-staand.jpg','SCHUIFDEUR EN BALUSTRADE','Eén hal, <i>twee keer staal</i>','50% 20%','h1'),
 tekst('HET RISICO','Twee leveranciers, <i>twee soorten zwart</i>','Balustrade en deur komen vaak van verschillende partijen. Dan verschillen profiel, kleur en afwerking net.','In een kleine hal ziet u dat meteen.'),
 half('hal-staand.jpg','Boven: <i>balustrade met glas</i>','Een schuin deel langs de trap en een recht deel langs de overloop. Zonder spijlen, dus het trappenhuis blijft open.','50% 16%'),
 half('hal-overloop.jpg','Maatwerk <i>op de hoek</i>','De twee frames sluiten bij de bovenste trede op elkaar aan.','50% 55%'),
 half('hal-schuifdeur.jpg','Beneden: <i>schuifdeur naar de keuken</i>','Drie glasvakken, een doorlopende afdeklijst voor de rail en softclose.','50% 50%'),
 foto('hal-doorkijk.jpg','HELDER GLAS','Vanuit de hal <i>kijkt u door tot buiten</i>','50% 50%'),
 tab('Hal <i>in één stijl</i>',[('Balustrade','Stalen frames met helder glas, schuin en recht'),('Deur','Enkele stalen schuifdeur met softclose'),('Kleur','Zwart, RAL 9005'),('Aanpak','Inmeten, maken en plaatsen door één partij')]),
 eind('Deur en balustrade <i>van één maker?</i>')]}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
    for n,s in D.items():
        h='<!doctype html><meta charset=utf-8><style>'+CSS+'</style>'+''.join(x+f'<div class=n>{i+1}/{len(s)}</div></div>' for i,x in enumerate(s))
        f=f'/tmp/{n}.html'; open(f,'w').write(h); g=b.new_page(viewport={'width':1080,'height':1350}); g.goto('file://'+f); g.wait_for_timeout(500)
        g.pdf(path=O+n+'-linkedin.pdf',width='1080px',height='1350px',print_background=True); g.screenshot(path=f'/tmp/{n}.png',full_page=True); g.close()
