"""RidderSoft Instagram-reel (stijl "Etalage"): case Bert Vos Auto's, van oude naar nieuwe website, rustig langs de nieuwe onderdelen.
Schrijft het podium (_rs/stage.html) in de lokale build van de site; capture.py filmt het. 1080x1920, 30 fps."""
import sys, re, json
DIST, FONTS_CSS, FILM_SRC = sys.argv[1], sys.argv[2], sys.argv[3]
FONTS = open(FONTS_CSS).read()
src = open(FILM_SRC).read()
SHIELD = re.search(r'SHIELD = "([^"]+)"', src).group(1); R = re.search(r'\nR = "([^"]+)"', src).group(1); S = re.search(r'\nS = "([^"]+)"', src).group(1)
LOGO = f'<svg viewBox="0 0 220 220" class="CLS"><path d="{SHIELD}" fill="none" stroke="#4E5D6E" stroke-width="9"/><rect x="104" y="0" width="12" height="34" fill="#2F6FE4"/><path d="{R}" fill="#16181C"/><path d="{S}" fill="#4E5D6E"/></svg>'
# tijden in seconden, na het invoegen van de rustpauzes in de stem
KOP = [(0.0,"Dit was de oude website"),(3.08,"De auto's stonden in een los kader"),(8.1,"En dit is de nieuwe"),(10.2,"WordPress, met eigen thema en eigen plugins"),
       (15.06,"Elke auto een eigen pagina"),(20.88,"De prijs op een kentekenplaat"),(24.68,"Het koersbord van de showroom"),
       (28.94,"Zoeken op aanvraag, in drie stappen"),(33.92,"De voorraad komt vanzelf binnen"),(37.66,"Bert werkt in VWE, de site volgt vanzelf")]
HTML = f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:540px;height:960px;overflow:hidden;background:#F7F3EC;font-family:'Schibsted Grotesk',sans-serif;color:#16181C}}
.top{{position:absolute;left:42px;right:42px;top:62px;height:32px;display:flex;align-items:center;gap:9px}}
.logo{{width:30px;height:30px}}
.wm{{font-family:'IBM Plex Sans';font-size:12.5px;letter-spacing:.32em;text-transform:uppercase}}.wm span{{color:#4E5D6E}}
.case{{margin-left:auto;font-size:14px;font-weight:500;color:#A7492A}}
h1{{position:absolute;left:42px;right:42px;top:112px;height:92px;display:flex;align-items:flex-end;font-family:'Bricolage Grotesque';font-weight:600;font-size:35px;line-height:1.08;letter-spacing:-.02em}}
h1 span{{display:block}}
.stip{{position:absolute;right:30px;top:196px;width:150px;height:150px;border-radius:50%;background:#EE8A3C;opacity:.9}}
.tel{{position:absolute;left:99px;top:226px;width:342px;height:608px;border-radius:30px;background:#16181C;padding:6px;box-shadow:0 30px 60px -28px rgba(22,24,40,.55)}}
.scherm{{position:relative;width:330px;height:596px;border-radius:25px;overflow:hidden;background:#10161D}}
.laag{{position:absolute;left:0;top:0;width:360px;height:650px;transform-origin:0 0;transform:scale(.9167);opacity:0;border:0;background:#fff}}
.laag img{{display:block;width:360px}}
.pil{{position:absolute;left:99px;top:210px;z-index:5;border-radius:999px;padding:6px 18px;font-size:15px;font-weight:500;color:#fff}}
.eind{{position:absolute;inset:0;z-index:6;background:#F7F3EC;display:flex;flex-direction:column;justify-content:center;padding:0 42px 110px;opacity:0}}
.eind .groot{{width:110px;height:110px}}
.eind h2{{font-family:'Bricolage Grotesque';font-weight:600;font-size:52px;line-height:1.04;letter-spacing:-.02em;margin-top:26px}}
.eind p{{font-size:22px;line-height:1.3;color:#4E5D6E;margin-top:16px}}
.eind .url{{font-family:'Bricolage Grotesque';font-weight:600;font-size:34px;letter-spacing:-.02em;margin-top:30px;display:inline-block;border-bottom:4px solid #EE8A3C;padding-bottom:5px;align-self:flex-start}}
</style><body>
<div class="stip" id="stip"></div>
<div class="top">{LOGO.replace("CLS","logo")}<span class="wm">Ridder<span>soft</span></span><span class="case">Bert Vos Auto's, Lienden</span></div>
<h1 id="kop"><span></span></h1>
<div class="pil" id="pil">Oud</div>
<div class="tel"><div class="scherm">
  <div class="laag" id="o1"><img src="/_rs/oud-home.webp"></div>
  <div class="laag" id="o2"><img src="/_rs/oud-occasions.webp"></div>
  <div class="laag" id="o3"><img src="/_rs/oud-auto.webp"></div>
  <iframe class="laag" id="home" src="/"></iframe>
  <iframe class="laag" id="auto" src="/occasions/mg-cyberster-4wd-gt-2025/"></iframe>
  <iframe class="laag" id="koers" src="/koersbord/"></iframe>
  <iframe class="laag" id="zoek" src="/zoeken-op-aanvraag/"></iframe>
  <iframe class="laag" id="occ" src="/occasions/"></iframe>
</div></div>
<div class="eind" id="eind">{LOGO.replace("CLS","groot")}<h2>Gemaakt door RidderSoft</h2><p>De nieuwe website van Bert Vos Auto's staat live.</p><div class="url">riddersoft.nl</div></div>
<script>
const KOP={json.dumps(KOP, ensure_ascii=False)};
const cl=x=>Math.min(1,Math.max(0,x)), zacht=x=>{{x=cl(x);return x*x*(3-2*x)}}, e=(t,t0,d=.5)=>zacht((t-t0)/d);
const $=id=>document.getElementById(id);
// laag, van, tot
const LAGEN=[["o1",0,3.0],["o2",3.0,5.6],["o3",5.6,8.1],["home",8.1,15.06],["auto",15.06,24.68],["koers",24.68,28.94],["zoek",28.94,33.92],["occ",33.92,99]];
let Y={{}};
window.meet=function(){{
  const top=(id,sel)=>{{const d=$(id).contentDocument;const el=d.querySelector(sel);return el?Math.round(el.getBoundingClientRect().top+$(id).contentWindow.scrollY):0}};
  Y={{plaat:top("auto",".plaat"),bk:top("koers","#bk"),werk:top("zoek","#werkkop"),stap:top("zoek","form")||520}};return Y;
}};
const pad=(t,p)=>{{for(let i=0;i<p.length-1;i++){{const [t0,y0]=p[i],[t1,y1]=p[i+1];if(t>=t0&&t<t1)return y0+(y1-y0)*zacht((t-t0)/(t1-t0))}}return p[p.length-1][1]}};
window.render=function(t){{
  for(const [id,a,b] of LAGEN){{const o=e(t,a,.4)*(1-e(t,b,.4));$(id).style.opacity=o;$(id).style.visibility=o<.005?"hidden":"visible"}}
  // oude schermen: langzaam omlaag schuiven
  for(const [id,a,b] of LAGEN.slice(0,3)){{const p=cl((t-a)/(b-a));$(id).querySelector("img").style.transform=`translateY(${{-130*zacht(p)}}px)`}}
  const sc=(id,y)=>$(id).contentWindow.scrollTo(0,y);
  sc("home",pad(t,[[0,0],[10.4,0],[15.0,430]]));
  sc("auto",pad(t,[[0,0],[18.6,0],[20.8,Math.max(0,Y.plaat-150)],[24.8,Math.max(0,Y.plaat-110)]]));
  sc("koers",pad(t,[[0,0],[25.1,0],[26.8,Math.max(0,Y.bk-70)],[29.0,Math.max(0,Y.bk+190)]]));
  sc("zoek",pad(t,[[0,0],[29.5,0],[31.3,Math.max(0,Y.stap-90)],[34.0,Math.max(0,Y.stap+40)]]));
  sc("occ",pad(t,[[0,0],[34.3,0],[42.3,1250]]));
  const k=[...KOP].reverse().find(k=>k[0]<=t)||KOP[0]; const i=KOP.indexOf(k);
  const sp=$("kop").firstChild; if(sp.textContent!==k[1]) sp.textContent=k[1];
  const p=e(t,k[0],.4), uit=(i<KOP.length-1)?e(t,KOP[i+1][0]-.22,.22):0;
  sp.style.opacity=p*(1-uit); sp.style.transform=`translateY(${{(1-p)*10}}px)`;
  const nieuw=t>=8.1; $("pil").textContent=nieuw?"Nieuw":"Oud"; $("pil").style.background=nieuw?"#2F6FE4":"#A7492A";
  $("pil").style.transform=`scale(${{1+.18*Math.sin(Math.PI*cl((t-8.1)/.5))}})`;
  $("stip").style.transform=`translate(${{-6*Math.sin(t/3)}}px,${{8*Math.sin(t/4)}}px) scale(${{nieuw?1:.7}})`;
  $("stip").style.opacity=nieuw?.9:.35;
  $("eind").style.opacity=e(t,42.2,.5);
}};
</script></body></html>"""
open(f"{DIST}/_rs/stage.html","w").write(HTML)
