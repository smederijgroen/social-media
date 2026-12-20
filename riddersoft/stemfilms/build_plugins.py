"""RidderSoft reel A: drie gratis WordPress-plugins (SEO, beveiliging, webshopwet). 1080x1920, 30 fps, 23.5 s.
Gebruik: python3 build_a.py <map met node_modules/@fontsource> <map met k-*.jpg> <uit.html>"""
import sys, base64, re
NM, K, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
import os; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "build_film.py")).read()
def f(pkg, file): return base64.b64encode(open(f"{NM}/node_modules/@fontsource/{pkg}/files/{file}", "rb").read()).decode()
FONTS = [("Bricolage", 600, "bricolage-grotesque", "bricolage-grotesque-latin-600-normal.woff2"),("Schibsted", 400, "schibsted-grotesk", "schibsted-grotesk-latin-400-normal.woff2"),
         ("Schibsted", 500, "schibsted-grotesk", "schibsted-grotesk-latin-500-normal.woff2"),("Plex", 400, "ibm-plex-sans", "ibm-plex-sans-latin-400-normal.woff2")]
FACE = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{f(p, fl)}) format('woff2')}}" for n, w, p, fl in FONTS)
SHIELD = re.search(r'SHIELD = "([^"]+)"', src).group(1); R = re.search(r'\nR = "([^"]+)"', src).group(1); S = re.search(r'\nS = "([^"]+)"', src).group(1)
def logo(cls="logo"):
    return f'<svg viewBox="0 0 220 220" class="{cls}"><path d="{SHIELD}" fill="none" stroke="#4E5D6E" stroke-width="9"/><rect x="104" y="0" width="12" height="34" fill="#2F6FE4"/><path d="{R}" fill="#16181C"/><path d="{S}" fill="#4E5D6E"/></svg>'
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#fff;font-family:'Schibsted';color:#16181C}
.bg{position:absolute;inset:0}
.top{position:absolute;left:84px;right:84px;top:230px;height:64px;display:flex;align-items:center;gap:18px;z-index:5}
.logo{width:60px;height:60px}.wm{font-family:'Plex';font-size:25px;letter-spacing:.32em;text-transform:uppercase}.wm span{color:#4E5D6E}
.sc{position:absolute;left:84px;right:84px;top:370px;bottom:380px;opacity:0}
h1{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em;font-size:112px;line-height:1.03}
h2{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em;font-size:104px;line-height:1.04}
.w{display:inline-block;opacity:0}.staal{color:#4E5D6E}
.cur{display:inline-block;width:13px;height:.82em;background:#2F6FE4;margin-left:14px;vertical-align:-.06em}
.lab{font-size:36px;font-weight:500;color:#A7492A;margin-bottom:18px;opacity:0}
.sub{font-size:50px;line-height:1.28;color:#4E5D6E;margin-top:28px}
.rij{display:flex;align-items:center;justify-content:space-between;padding:38px 0;border-bottom:3px solid #E3E8EE;opacity:0}
.rij b{font-family:'Bricolage';font-weight:600;font-size:72px;letter-spacing:-.02em}
.rij span{font-size:34px;font-weight:500;color:#A7492A}
.kaart{position:absolute;left:-36px;right:-36px;border-radius:28px;overflow:hidden;box-shadow:0 30px 70px -30px rgba(22,24,40,.55);opacity:0;background:#0d1836}
.kaart img{width:100%;display:block}
.kaart .twee{position:absolute;inset:0;opacity:0}.kaart .twee img{height:100%;object-fit:cover}
.pil{display:inline-flex;align-items:center;background:#16181C;color:#fff;border-radius:999px;height:120px;padding:0 64px;font-size:50px;font-weight:500;margin-top:60px;opacity:0}
.url{font-family:'Bricolage';font-weight:600;font-size:86px;letter-spacing:-.02em;margin-top:56px;opacity:0;display:inline-block;border-bottom:8px solid #EE8A3C;padding-bottom:10px}
.groot{width:190px;height:190px}
.lijn{position:absolute;left:84px;right:84px;bottom:330px;height:4px;background:#E3E8EE;z-index:5}
.lijn i{position:absolute;left:0;top:0;height:4px;width:0;background:#2F6FE4}
.lijn i:after{content:'';position:absolute;right:-7px;top:-6px;width:16px;height:16px;border-radius:50%;background:#2F6FE4}
"""
def words(txt, times, cls=""):
    return " ".join(f'<span class="w {cls}" data-t="{t}">{w}</span>' for w, t in zip(txt.split(), times))
IMG = f"file://{K}"
HTML = f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>
<div class="bg" id="bg"></div>
<div class="top">{logo()}<span class="wm">Ridder<span>soft</span></span></div>
<div class="sc" id="s1"><h1>{words("Heeft u een", [0.0,0.24,0.4])}<br>{words("WordPress&#8209;site?", [0.72])}<span class="cur" id="c1"></span></h1></div>
<div class="sc" id="s2"><h2>{words("Drie gratis plugins", [2.44,2.72,3.32])}<br>{words("voor u.", [3.6,3.76], "staal")}</h2>
  <div style="margin-top:60px">
  <div class="rij in" data-t="2.5"><b>RidderSEO</b><span>Vindbaarheid</span></div>
  <div class="rij in" data-t="2.9"><b>RidderShield</b><span>Beveiliging</span></div>
  <div class="rij in" data-t="3.3"><b>Webshopwet</b><span>Webshopregels</span></div></div></div>
<div class="sc" id="s3"><div class="lab in" data-t="4.48">Vindbaarheid</div><h2>{words("RidderSEO", [4.48])}</h2>
  <p class="sub">{words("Uw SEO-score en Google-voorbeeld, direct in de editor.", [6.12,6.32,7.28,7.44,8.56,8.88,9.0,9.24])}</p>
  <div class="kaart in" data-t="5.0" style="top:640px"><img src="{IMG}/k-seo1.jpg"><div class="twee" id="seo2"><img src="{IMG}/k-seo2.jpg"></div></div></div>
<div class="sc" id="s4"><div class="lab in" data-t="10.0">Beveiliging</div><h2>{words("RidderShield", [10.0])}</h2>
  <p class="sub">{words("Elke nacht een controle.", [11.84,12.16,12.3,12.4])} {words("Alarm bij een datalek.", [13.16,13.44,13.6,13.84], "staal")}</p>
  <div class="kaart in" data-t="10.6" style="top:520px"><img src="{IMG}/k-shield1.jpg"></div>
  <div class="kaart in" data-t="13.1" style="top:930px;left:0;right:0"><img src="{IMG}/k-shield2.jpg"></div></div>
<div class="sc" id="s5"><div class="lab in" data-t="14.84">Webshopregels</div><h2>{words("Webshopwet", [15.2])}</h2>
  <p class="sub">{words("De herroepingsknop voor WooCommerce.", [16.44,16.56,17.36,17.48])}</p>
  <div class="kaart in" data-t="15.6" style="top:560px"><img src="{IMG}/k-wet.jpg"></div></div>
<div class="sc" id="s6">{logo("logo groot")}<h2 style="margin-top:44px">{words("Gratis te downloaden.", [18.56,18.96,19.24])}</h2>
  <div class="url" id="url">plugin.riddersoft.nl</div></div>
<div class="lijn"><i id="voort"></i></div>
<script>
const cl=(x)=>Math.min(1,Math.max(0,x));const e=(t,t0,d=0.5)=>{{const x=cl((t-t0)/d);return 1-Math.pow(1-x,3)}};const $=(id)=>document.getElementById(id);
const SC=[["s1",0,1.68],["s2",1.68,4.45],["s3",4.45,9.95],["s4",9.95,14.8],["s5",14.8,18.52],["s6",18.52,99]];
const BG={{s1:"#FFFFFF",s2:"#F1F4F7",s3:"#FFFFFF",s4:"#F7F3EC",s5:"#FFFFFF",s6:"#F1F4F7"}};
function inn(el,t,y,d){{const p=e(t,parseFloat(el.dataset.t),d);el.style.opacity=p;el.style.transform=`translateY(${{(1-p)*y}}px)`}}
window.render=function(t){{let bg="#FFFFFF";
  for(const [id,a,b] of SC){{$(id).style.opacity=e(t,a,0.3)*(1-e(t,b-0.22,0.22));if(t>=a&&t<b)bg=BG[id]}}
  $("bg").style.background=bg;
  document.querySelectorAll(".w").forEach(el=>inn(el,t,18,0.32));
  document.querySelectorAll(".in").forEach(el=>inn(el,t,40,0.55));
  $("c1").style.opacity=(t>1.0&&Math.floor(t*2)%2===0)?1:0;
  $("seo2").style.opacity=e(t,7.3,0.6);
  const up=e(t,20.0,0.5);$("url").style.opacity=up;$("url").style.transform=`translateY(${{(1-up)*24}}px)`;
  $("voort").style.width=(cl(t/22.1)*100)+"%";}};
window.render(0);
</script></body></html>"""
open(OUT,"w").write(HTML)
