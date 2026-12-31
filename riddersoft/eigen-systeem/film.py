"""RidderSoft-reel 'Website nodig?': 1080x1920, 30 fps, 42 s, met stem Ido.
Gebruik: python3 film.py <map met node_modules/@fontsource> <uit.html>
Daarna: node film.js <uit.html> <map voor frames>, en geluid.py voor stem en muziek.
beelden/ komt uit scenes.py (Blender), schermen/ zijn opnames van de echte RidderSoft-omgeving met voorbeeldgegevens."""
import base64, json, os, sys

HIER = os.path.dirname(os.path.abspath(__file__))
NM, UIT = sys.argv[1], sys.argv[2]


def font(naam, dikte, pakket):
    pad = f"{NM}/node_modules/@fontsource/{pakket}/files/{pakket}-latin-{dikte}-normal.woff2"
    data = base64.b64encode(open(pad, "rb").read()).decode()
    return f"@font-face{{font-family:'{naam}';font-weight:{dikte};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


FONTS = font("Bricolage", 600, "bricolage-grotesque") + font("Schibsted", 500, "schibsted-grotesk") + font("Plex", 400, "ibm-plex-sans")
LOGO = open(f"{HIER}/../../logos/riddersoft-logo.svg").read()
CHECK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="#2F6FE4"/><path d="M6.8 12.4l3.5 3.5 7-7.4" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# scene: begin, eind, 3D-beeld, schermmaat in css-px, schermen [tijd, naam], tikken [tijd, x, y]
SCENES = [
    dict(b=0, e=5.85, beeld="laptop", maat=[900, 568], rond=14,
         schermen=[[0, "site0"], [1.6, "cms0"], [4.0, "site0"]], tikken=[]),
    dict(b=5.85, e=13.3, beeld="socials", maat=[320, 682], rond=30,
         schermen=[[0, "soc0"], [6.9, "soc1"], [7.9, "soc2"], [8.6, "soc3"], [8.9, "soc4"], [9.2, "soc5"], [9.5, "soc6"], [9.9, "soc7"], [10.6, "soc8"]],
         tikken=[[10.3, 160, 619]]),
    dict(b=13.3, e=21.25, beeld="auto", maat=[320, 682], rond=30,
         schermen=[[0, "auto0"], [17.7, "auto1"], [18.0, "auto2"], [18.3, "auto3"], [19.1, "auto4"], [20.0, "auto5"]],
         tikken=[[18.8, 160, 567]]),
    dict(b=21.25, e=26.0, beeld="salon", maat=[320, 682], rond=30,
         schermen=[[0, "boek0"], [22.7, "boek1"], [23.8, "boek2"], [24.9, "boek4"]],
         tikken=[[22.4, 160, 362], [23.5, 136, 550], [24.6, 193, 628]]),
    dict(b=26.0, e=29.95, beeld="kassa", maat=[560, 761], rond=16,
         schermen=[[0, "kas0"], [27.6, "kas1"], [29.0, "kas2"]], tikken=[[28.7, 280, 721]]),
    dict(b=29.95, e=35.7, beeld="portaal", maat=[320, 682], rond=30,
         schermen=[[0, "sup1"], [31.2, "sup2"], [31.8, "sup3"], [32.15, "sup4"], [32.5, "sup5"], [33.5, "sup7"]],
         tikken=[[33.2, 98, 509]]),
]
KOPPEN = [
    [0, 4.2, "Website<br>nodig?"], [4.25, 5.75, "Wij bouwen<br>ze allebei."],
    [5.95, 8.35, "Uw socials gaan<br>automatisch mee."], [8.45, 13.2, "Eén bericht,<br>drie kanalen."],
    [13.45, 17.0, "Een autobedrijf?<br>Wij koppelen uw voorraad."], [17.1, 21.15, "Kenteken invullen,<br>gegevens erin."],
    [21.4, 25.9, "Een kapsalon?<br>Eén compleet systeem."], [26.1, 29.85, "Boekingen, agenda<br>en kassa."],
    [30.1, 31.45, "Iets kleins<br>aanpassen?"], [31.55, 33.65, "Stuur een berichtje<br>in het portaal."], [33.75, 35.6, "Wij staan<br>voor u klaar."],
]
# los kaartje over het beeld: begin, eind, links, boven, tekst, vinkje vanaf
PILLEN = [
    [2.05, 5.7, 90, 1420, "Eigen CMS", 2.3], [3.25, 5.7, 560, 1420, "WordPress", 3.5],
    [10.7, 13.15, 330, 1085, "Facebook", 10.9], [11.6, 13.15, 330, 1205, "Instagram", 11.8], [12.5, 13.15, 330, 1325, "LinkedIn", 12.7],
    [15.1, 17.4, 330, 1490, "Uw voorraad", None], [16.1, 17.4, 330, 1610, "Uw website", 16.4],
]

hoeken = {s["beeld"]: json.load(open(f"{HIER}/beelden/{s['beeld']}.json"))["hoeken"] for s in SCENES}
scenes = "".join(
    f'<section class="sc"><img class="ach" src="file://{HIER}/beelden/{s["beeld"]}.jpg"><div class="scherm" style="width:{s["maat"][0]}px;height:{s["maat"][1]}px;border-radius:{s["rond"]}px">'
    + "".join(f'<img src="file://{HIER}/schermen/{n}.jpg">' for _, n in s["schermen"])
    + "".join(f'<i class="tik" style="left:{x}px;top:{y}px"></i>' for _, x, y in s["tikken"])
    + '<b class="glans"></b></div></section>' for s in SCENES)
koppen = "".join(f"<h1>{k[2]}</h1>" for k in KOPPEN)
pillen = "".join(f'<div class="pil" style="left:{p[2]}px;top:{p[3]}px">{p[4]}{"<span>" + CHECK + "</span>" if p[5] else ""}</div>' for p in PILLEN)

CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden;background:#F1F4F7;color:#16181C;font-family:Schibsted;font-weight:500}
.sc{position:absolute;inset:0;opacity:0;transform-origin:540px 1080px}.ach{position:absolute;width:1080px;height:1920px}
.scherm{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden;background:#fff}.scherm img{position:absolute;inset:0;width:100%;height:100%;opacity:0}
.glans{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.16) 0,rgba(255,255,255,0) 32%)}
.tik{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(47,111,228,.35);border:2.5px solid rgba(47,111,228,.9);opacity:0}
.merk{position:absolute;left:84px;top:150px;display:flex;align-items:center;gap:18px}.merk svg{width:58px;height:58px}.merk span{font:400 32px Plex}
h1{position:absolute;left:84px;right:60px;top:240px;font:600 84px/1.06 Bricolage;letter-spacing:-.025em;opacity:0}
.pil{position:absolute;height:100px;min-width:420px;padding:0 24px 0 36px;border-radius:24px;background:#fff;box-shadow:0 2px 4px rgba(41,48,61,.08),0 24px 48px -18px rgba(41,48,61,.4);display:flex;align-items:center;justify-content:space-between;gap:24px;font-size:42px;opacity:0}
.pil span,.pil svg{width:52px;height:52px;display:block}
#eind{position:absolute;inset:0;background:#F1F4F7;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:120px}
#eind svg{width:260px;height:260px}#eind .wm{font:400 60px Plex;margin-top:34px}#eind .url{font:600 118px Bricolage;letter-spacing:-.03em;margin-top:70px}#eind p{font-size:44px;line-height:1.35;color:#4E5D6E;margin-top:26px}
#weg{position:absolute;inset:0;background:#F1F4F7;opacity:0}"""

JS = """
const S=%s,H=%s,K=%s,P=%s;
const $=q=>[...document.querySelectorAll(q)];
const kl=x=>Math.min(1,Math.max(0,x)),zacht=x=>{x=kl(x);return x*x*(3-2*x)},uit=x=>1-Math.pow(1-kl(x),3);
function matrix(w,h,q){ // rechthoek w x h op de vier hoeken q (linksboven, rechtsboven, rechtsonder, linksonder)
  const [[a,b],[c,d],[e,f],[g,i]]=q,x1=c-e,x2=g-e,x3=a-c+e-g,y1=d-f,y2=i-f,y3=b-d+f-i,n=x1*y2-x2*y1;
  const u=(x3*y2-x2*y3)/n,v=(x1*y3-x3*y1)/n;
  return `matrix3d(${[(c-a+u*c)/w,(d-b+u*d)/w,0,u/w,(g-a+v*g)/h,(i-b+v*i)/h,0,v/h,0,0,1,0,a,b,0,1]})`}
const sc=$('.sc'),h1=$('h1'),pil=$('.pil');
sc.forEach((el,n)=>{el.scherm=el.querySelector('.scherm');el.scherm.style.transform=matrix(...S[n].maat,H[S[n].beeld]);el.im=[...el.querySelectorAll('.scherm img')];el.tik=[...el.querySelectorAll('.tik')]});
window.render=t=>{
  S.forEach((s,n)=>{const el=sc[n],o=n?zacht((t-s.b+.25)/.5):1,weg=t>s.e+.3;
    el.style.opacity=weg?0:o;el.style.visibility=o&&!weg?'visible':'hidden';
    el.style.transform=`scale(${1+.035*kl((t-s.b)/(s.e-s.b))})`;
    s.schermen.forEach(([b],k)=>{el.im[k].style.opacity=k?zacht((t-b)/(/soc[3-7]|auto[1-3]|sup[3-5]/.test(s.schermen[k][1])?.05:.3)):1});
    s.tikken.forEach(([b],k)=>{const p=(t-b)/.55,i=el.tik[k];i.style.opacity=p<0||p>1?0:Math.min(1,p*6)*(1-zacht((p-.5)*2));i.style.transform=`scale(${.5+.7*uit(p)})`})});
  K.forEach(([b,e],n)=>{const i=b?uit((t-b)/.45):1,o=1-zacht((t-e+.2)/.25);h1[n].style.opacity=Math.min(i,o);h1[n].style.transform=`translateY(${(1-i)*26}px)`});
  P.forEach((p,n)=>{const i=uit((t-p[0])/.45),o=1-zacht((t-p[1])/.3),el=pil[n];el.style.opacity=Math.min(i,o);el.style.transform=`translateY(${(1-i)*30}px) scale(${.96+.04*i})`;
    const c=el.querySelector('span');if(c)c.style.transform=`scale(${uit((t-p[5])/.35)})`});
  const z=zacht((t-35.45)/.6);eind.style.opacity=z;eind.style.visibility=z?'visible':'hidden';merk.style.opacity=1-z;
  [...eind.children].forEach((c,n)=>{const i=uit((t-35.7-[0,.25,1.35,1.8][n])/.6);c.style.opacity=i;c.style.transform=`translateY(${(1-i)*24}px)`});
  weg.style.opacity=zacht((t-41.1)/.85)};
Promise.all([document.fonts.ready,...$('img').map(i=>i.decode())]).then(()=>{render(0);window.klaar=1});
""" % tuple(json.dumps(x) for x in (SCENES, hoeken, KOPPEN, PILLEN))

open(UIT, "w").write(f"""<!doctype html><meta charset="utf-8"><style>{FONTS}{CSS}</style>{scenes}<div class="merk" id="merk">{LOGO}<span>RidderSoft</span></div>{koppen}{pillen}
<div id="eind">{LOGO}<div class="wm">RidderSoft</div><div class="url">riddersoft.nl</div><p>Websites, koppelingen<br>en systemen op maat.</p></div><div id="weg"></div><script>{JS}</script>""")
