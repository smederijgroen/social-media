"""RidderSoft promofilm met stem: 'Een nieuwe website nodig?' 1080x1350, 30 fps.
Gebruik: python3 build_film.py <map met node_modules/@fontsource> <riddersoft-repo> <uit.html>"""
import sys, base64
NM, SITE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
IMG = f"file://{SITE}/public/img"
def f(pkg, file):
    return base64.b64encode(open(f"{NM}/node_modules/@fontsource/{pkg}/files/{file}", "rb").read()).decode()
FONTS = [("Bricolage", 600, "bricolage-grotesque", "bricolage-grotesque-latin-600-normal.woff2"),
         ("Schibsted", 400, "schibsted-grotesk", "schibsted-grotesk-latin-400-normal.woff2"),
         ("Schibsted", 500, "schibsted-grotesk", "schibsted-grotesk-latin-500-normal.woff2"),
         ("Plex", 400, "ibm-plex-sans", "ibm-plex-sans-latin-400-normal.woff2")]
FACE = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{f(p, fl)}) format('woff2')}}" for n, w, p, fl in FONTS)
SHIELD = "M96 16 L24 40 V112 C24 160 62 194 110 208 C158 194 196 160 196 112 V40 L124 16"
R = "M72.45 140L65.79 140L65.79 70.16L88.57 70.16Q95.98 70.16 100.99 72.85Q106.01 75.55 108.56 80.28Q111.12 85.02 111.12 91.20Q111.12 97.30 108.56 101.98Q106.01 106.67 101.04 109.30Q99.63 110.05 98.04 110.56L114.02 140L106.34 140L91.20 111.83Q89.93 111.92 88.62 111.92L72.45 111.92L72.45 140M72.45 76.11L72.45 105.92L88.34 105.92Q93.77 105.92 97.34 104.09Q100.90 102.27 102.70 98.96Q104.51 95.66 104.51 91.20Q104.51 86.61 102.70 83.23Q100.90 79.86 97.31 77.98Q93.73 76.11 88.29 76.11"
S = "M135.91 141.17Q128.78 141.17 123.48 138.80Q118.19 136.44 115.16 132.20Q112.14 127.95 111.77 122.33L118.56 122.33Q118.94 126.50 121.30 129.34Q123.67 132.17 127.49 133.65Q131.31 135.13 135.91 135.13Q141.11 135.13 145.12 133.39Q149.13 131.66 151.42 128.54Q153.72 125.42 153.72 121.30Q153.72 117.83 151.91 115.46Q150.11 113.09 146.85 111.45Q143.59 109.81 139.19 108.55L130.94 106.16Q122.59 103.72 118.09 99.31Q113.59 94.91 113.59 88.30Q113.59 82.63 116.62 78.31Q119.64 74 124.84 71.59Q130.05 69.17 136.52 69.17Q143.13 69.17 148.16 71.61Q153.20 74.05 156.13 78.22Q159.06 82.39 159.30 87.73L152.78 87.73Q152.17 81.92 147.67 78.55Q143.17 75.17 136.33 75.17Q131.55 75.17 127.89 76.84Q124.23 78.50 122.17 81.38Q120.11 84.27 120.11 88.02Q120.11 91.63 122.15 94.04Q124.19 96.45 127.38 98Q130.56 99.55 133.89 100.53L141.20 102.64Q144.58 103.58 147.95 105.03Q151.33 106.48 154.09 108.66Q156.86 110.84 158.55 113.96Q160.23 117.08 160.23 121.39Q160.23 127.02 157.33 131.52Q154.42 136.02 148.96 138.59Q143.50 141.17 135.91 141.17"
def logo(cls="logo"):
    return f'<svg viewBox="0 0 220 220" class="{cls}"><path d="{SHIELD}" fill="none" stroke="#4E5D6E" stroke-width="9"/><rect class="lc" x="104" y="0" width="12" height="34" fill="#2F6FE4"/><path d="{R}" fill="#16181C"/><path d="{S}" fill="#4E5D6E"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" width="34" height="34"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#2F6FE4" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#fff;font-family:'Schibsted';color:#16181C}
.top{position:absolute;left:84px;right:84px;top:84px;height:64px;display:flex;align-items:center;gap:18px;z-index:5}
.logo{width:60px;height:60px}
.wm{font-family:'Plex';font-size:25px;letter-spacing:.32em;text-transform:uppercase}.wm span{color:#4E5D6E}
.bg{position:absolute;inset:0}
.sc{position:absolute;left:84px;right:84px;top:200px;bottom:120px;opacity:0}
h1{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em;font-size:112px;line-height:1.03}
h2{font-family:'Bricolage';font-weight:600;letter-spacing:-.02em;font-size:88px;line-height:1.05}
.w{display:inline-block;opacity:0}
.cur{display:inline-block;width:12px;height:.82em;background:#2F6FE4;margin-left:14px;vertical-align:-.06em}
.sub{font-size:44px;line-height:1.3;color:#4E5D6E;margin-top:28px}
.staal{color:#4E5D6E}
.browser{position:absolute;left:0;right:0;top:470px;height:520px;background:#F1F4F7;border-radius:24px;padding:34px 38px;opacity:0}
.dots{display:flex;gap:10px;margin-bottom:30px}.dots i{width:16px;height:16px;border-radius:50%;background:#C9D2DC}
.blk{background:#D9E0E8;border-radius:10px;position:absolute}
.strike{position:absolute;left:-10px;top:255px;height:8px;width:0;background:#A7492A;border-radius:4px;transform:rotate(-8deg);transform-origin:left center}
.tag{position:absolute;right:28px;top:26px;font-size:28px;font-weight:500;color:#A7492A;background:#F6E6DC;border-radius:999px;padding:8px 22px;opacity:0}
.rij3{display:flex;align-items:center;gap:44px;height:292px;opacity:0}
.rij3 img{width:430px;height:268px;object-fit:cover;border-radius:16px;box-shadow:0 24px 56px -28px rgba(41,48,61,.35)}
.rij3 b{font-family:'Bricolage';font-weight:600;font-size:66px;letter-spacing:-.02em;line-height:1.05}
.nr{display:block;font-family:'Schibsted';font-size:30px;font-weight:500;color:#A7492A;letter-spacing:0;margin-bottom:10px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:44px}
.tegel{opacity:0}
.tegel img{width:100%;height:250px;object-fit:cover;border-radius:16px;display:block}
.tegel b{display:block;font-family:'Bricolage';font-weight:600;font-size:48px;letter-spacing:-.02em;margin-top:14px}
.villa{position:absolute;left:-84px;right:-84px;top:230px;height:672px;opacity:0;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 12%,#000 88%,transparent 100%)}
.villa img{width:100%;height:100%;object-fit:cover}
.stroom{position:absolute;left:0;right:0;top:880px;height:130px}
.krt{position:absolute;top:0;height:120px;width:330px;background:#fff;border-radius:24px;box-shadow:0 1px 2px rgba(41,48,61,.05),0 24px 56px -28px rgba(41,48,61,.35);display:flex;align-items:center;gap:16px;padding:0 30px;font-size:32px;font-weight:500;opacity:0}
.pijl{position:absolute;left:344px;top:57px;height:6px;width:0;background:#2F6FE4;border-radius:3px}
.pijl:after{content:'';position:absolute;right:-9px;top:-7px;width:20px;height:20px;border-radius:50%;background:#2F6FE4}
.prijs{font-family:'Bricolage';font-weight:600;font-size:300px;letter-spacing:-.03em;line-height:1;font-variant-numeric:tabular-nums;display:inline-block;position:relative;margin-top:40px;opacity:0}
.prijs small{font-size:150px;vertical-align:.42em;margin-right:16px}
.ond{position:absolute;left:0;bottom:-18px;height:14px;width:0;background:#EE8A3C;border-radius:7px}
.groot{width:200px;height:200px}
.pil{display:inline-flex;align-items:center;background:#16181C;color:#fff;border-radius:999px;height:112px;padding:0 60px;font-size:46px;font-weight:500;margin-top:56px;opacity:0}
.url{font-family:'Bricolage';font-weight:600;font-size:92px;letter-spacing:-.02em;margin-top:56px;opacity:0}
.lijn{position:absolute;left:84px;right:84px;bottom:72px;height:4px;background:#E3E8EE;z-index:5}
.lijn i{position:absolute;left:0;top:0;height:4px;width:0;background:#2F6FE4}
.lijn i:after{content:'';position:absolute;right:-7px;top:-6px;width:16px;height:16px;border-radius:50%;background:#2F6FE4}
"""

def words(txt, times, cls=""):
    return " ".join(f'<span class="w {cls}" data-t="{t}">{w}</span>' for w, t in zip(txt.split(), times))

HTML = f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{FACE}{CSS}</style><body>
<div class="bg" id="bg"></div>
<div class="top">{logo()}<span class="wm">Ridder<span>soft</span></span></div>

<div class="sc" id="s1">
  <h1>{words("Een nieuwe website nodig?", [0.0, 0.2, 0.4, 0.92])}<span class="cur" id="c1"></span></h1>
</div>
<div class="sc" id="s2">
  <h2>{words("Bij RidderSoft krijgt u", [1.6, 1.84, 2.36, 2.64])}<br>{words("geen standaard sjabloon.", [2.8, 3.04, 3.44], "staal")}</h2>
</div>
<div class="sc" id="s12" style="opacity:1">
  <div class="browser" id="br"><div class="dots"><i></i><i></i><i></i></div>
    <div class="blk" style="left:38px;top:96px;width:300px;height:40px"></div>
    <div class="blk" style="left:38px;top:160px;width:420px;height:26px"></div>
    <div class="blk" style="left:38px;top:204px;width:360px;height:26px"></div>
    <div class="blk" style="left:38px;top:270px;width:190px;height:60px;border-radius:999px"></div>
    <div class="blk" style="right:38px;top:96px;width:330px;height:234px"></div>
    <div class="blk" style="left:38px;top:372px;width:262px;height:112px"></div>
    <div class="blk" style="left:325px;top:372px;width:262px;height:112px"></div>
    <div class="blk" style="left:612px;top:372px;width:262px;height:112px"></div>
    <div class="tag" id="tag">Standaard sjabloon</div>
    <div class="strike" id="strike"></div>
  </div>
</div>

<div class="sc" id="s3">
  <div class="rij3" data-t="4.3"><img src="{IMG}/configurators/dvs-deur.jpg"><b><span class="nr">1</span>Ontwerpen</b></div>
  <div class="rij3" data-t="5.2"><img src="{IMG}/3d/laspaumellemal-render.webp"><b><span class="nr">2</span>Tekenen<br>in 3D</b></div>
  <div class="rij3" data-t="6.35"><img src="{IMG}/configurators/sp-hekwerk.jpg"><b><span class="nr">3</span>Bouwen.<br><span class="staal w" data-t="6.96">Alles zelf.</span></b></div>
</div>

<div class="sc" id="s4">
  <h2>{words("Voor elk bedrijf.", [7.92, 8.12, 8.32])}</h2>
  <p class="sub w" data-t="9.08" style="display:block">Met extra ervaring in:</p>
  <div class="grid">
    <div class="tegel" data-t="10.1"><img src="{IMG}/configurators/sp-poort.jpg"><b>Metaal</b></div>
    <div class="tegel" data-t="11.0"><img src="{IMG}/3d/kantoor-glaswanden-dordrecht.webp"><b>Glas</b></div>
    <div class="tegel" data-t="11.5"><img src="{IMG}/configurators/rb-aanbouw.jpg"><b>Bouw</b></div>
    <div class="tegel" data-t="12.0"><img src="{IMG}/3d/beursstand-expolinc-render.webp"><b>Standbouw</b></div>
  </div>
</div>

<div class="sc" id="s5">
  <h2>{words("Uw aanvragen direct", [13.0, 13.24, 14.2])}<br>{words("in uw eigen systeem.", [14.44, 14.56, 14.76, 15.09], "staal")}</h2>
  <div class="villa" id="villa"><img src="{IMG}/huis/villa-website-als-huis.jpg"></div>
  <div class="stroom">
    <div class="krt" id="k1" style="left:0">Nieuwe aanvraag</div>
    <div class="pijl" id="pijl"></div>
    <div class="krt" id="k2" style="right:0">{CHECK}Uw systeem</div>
  </div>
</div>

<div class="sc" id="s6">
  <h2>{words("Een website vanaf", [16.2, 16.56, 16.84])}</h2>
  <div class="prijs" id="prijs"><small>€</small>995<i class="ond" id="ond"></i></div>
</div>

<div class="sc" id="s7">
  {logo("logo groot")}
  <h2 style="margin-top:40px">{words("Begin met de gratis", [19.36, 19.56, 19.68, 19.96])}<br>{words("aanvraag-scan.", [20.24])}</h2>
  <div class="url" id="url">riddersoft.nl<span class="cur" id="c7"></span></div>
</div>

<div class="lijn"><i id="voort"></i></div>
<script>
const DUR=24.5;
const cl=(x)=>Math.min(1,Math.max(0,x));
const e=(t,t0,d=0.5)=>{{const x=cl((t-t0)/d);return 1-Math.pow(1-x,3)}};
const $=(id)=>document.getElementById(id);
const SC=[["s1",0,1.6],["s2",1.6,4.27],["s3",4.27,7.9],["s4",7.9,13.0],["s5",13.0,16.2],["s6",16.2,19.3],["s7",19.3,99]];
const BG={{s1:"#FFFFFF",s2:"#FFFFFF",s3:"#F1F4F7",s4:"#FFFFFF",s5:"#FFFFFF",s6:"#F7F3EC",s7:"#FFFFFF"}};
function inn(el,t,y=28,d=0.45){{const t0=parseFloat(el.dataset.t);const p=e(t,t0,d);el.style.opacity=p;el.style.transform=`translateY(${{(1-p)*y}}px)`}}
window.render=function(t){{
  let bg="#FFFFFF";
  for(const [id,a,b] of SC){{const o=e(t,a,0.3)*(1-e(t,b-0.22,0.22));$(id).style.opacity=o;if(t>=a&&t<b)bg=BG[id]}}
  $("bg").style.background=bg;
  document.querySelectorAll(".w").forEach(el=>inn(el,t,18,0.32));
  document.querySelectorAll(".rij3").forEach(el=>inn(el,t,40,0.55));
  document.querySelectorAll(".tegel").forEach(el=>inn(el,t,34,0.5));
  const blink=(Math.floor(t*2)%2===0)?1:0;
  $("c1").style.opacity=t>1.0?blink:0; $("c7").style.opacity=t>21.9?blink:0;
  // sjabloon
  const br=$("br");const pin=e(t,0.55,0.6);const weg=e(t,3.5,0.6);
  br.style.opacity=pin*(1-weg)*(1-0.45*e(t,2.8,0.5));
  br.style.transform=`translateY(${{(1-pin)*40+weg*60}}px) rotate(${{-2*e(t,2.8,0.5)}}deg)`;
  $("tag").style.opacity=e(t,2.2,0.3);
  $("strike").style.width=(e(t,2.85,0.5)*940)+"px";
  // villa en stroom
  const v=$("villa");const vp=e(t,13.05,0.7);v.style.opacity=vp;v.style.transform=`scale(${{1.06-0.06*e(t,13.05,3.2)}})`;
  const k1=e(t,13.3,0.4),k2=e(t,15.0,0.4);
  $("k1").style.opacity=k1;$("k1").style.transform=`translateY(${{(1-k1)*24}}px)`;
  $("k2").style.opacity=k2;$("k2").style.transform=`scale(${{0.92+0.08*k2}})`;
  $("pijl").style.width=(e(t,14.1,0.9)*224)+"px";$("pijl").style.opacity=t>14.05?1:0;
  // prijs
  const pp=e(t,17.1,0.5);$("prijs").style.opacity=pp;$("prijs").style.transform=`translateY(${{(1-pp)*40}}px)`;
  $("ond").style.width=(e(t,17.7,0.7)*100)+"%";
  // slot
  const up=e(t,21.25,0.45);$("url").style.opacity=up;$("url").style.transform=`translateY(${{(1-up)*24}}px)`;
  document.querySelectorAll(".groot .lc").forEach(c=>c.style.opacity=(t>19.4&&t<21.9)?blink:1);
  $("voort").style.width=(cl(t/22.7)*100)+"%";
}};
window.render(0);
</script></body></html>"""
open(OUT, "w").write(HTML)
