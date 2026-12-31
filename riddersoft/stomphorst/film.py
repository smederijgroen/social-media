"""Reels over Stomphorst Truckservice, 1080x1920, 30 fps, met stem Ido.
Gebruik: python3 film.py <1|2> <map met node_modules/@fontsource> <uitmap>  -> film<n>.html en geluid<n>.wav
Daarna: node film.js <uitmap>/film<n>.html <map voor frames> <duur>. Alle tijden hieronder zijn tijden in de opname van de stem;
PAUZES schuift extra rust in, en f() rekent om naar de tijd in de film.
beelden/ komt uit scenes.py (Blender; truck.py zet eerst de 3D-truck uit de repo stomphorst-website klaar), laptop, salon en kassa uit eigen-systeem.
schermen/: de echte app van Stomphorst, lokaal gedraaid met een echt onderdeel uit het aanbod; nl, de, en en pc zijn opnames van de site die live staat."""
import base64, json, os, subprocess, sys
import numpy as np
HIER = os.path.dirname(os.path.abspath(__file__)); NR, NM, UIT = int(sys.argv[1]), sys.argv[2], sys.argv[3]
TEL, SMAL = [360, 767], [320, 682]
if NR == 1:
    PAUZES, DUUR = [(4.4, .35), (9.24, .3), (10.38, .7), (12.08, .8), (13.98, .7), (19.4, .3)], 29
    SCENES = [
        dict(b=0, e=4.45, beeld="truck", v=[dict(maat=TEL, s=[[0, "app0"], [3.1, "app1"]], t=[[2.8, 180, 175]])]),
        dict(b=4.45, e=9.27, beeld="laptop", v=[dict(maat=[900, 568], rond=14, s=[[0, "pc0"], [6.95, "pc5"]])]),
        dict(b=9.27, e=14.0, beeld="truck", v=[dict(maat=TEL, s=[[0, "app1"], [9.75, "app2"], [10.42, "app3"], [10.55, "naam1"], [10.7, "naam2"], [10.85, "naam3"], [11.0, "tekst0"], [11.15, "tekst1"], [11.35, "tekst2"], [11.55, "tekst3"], [11.75, "tekst4"], [12.0, "klaar"], [12.3, "voor"], [13.15, "online"]],
             t=[[9.5, 180, 295], [12.07, 180, 599], [12.95, 98, 68]])]),
        dict(b=14.0, e=19.42, beeld="talen", v=[dict(maat=TEL, s=[[0, "zwart"], [14.9, "de"]]), dict(maat=TEL, s=[[0, "zwart"], [15.3, "en"]]), dict(maat=TEL, s=[[0, "nl"]])]),
    ]
    KOPPEN = [[0, 2.05, "Een onderdeel op<br>uw website zetten?"], [2.15, 4.4, "Gewoon met<br>uw telefoon."], [4.6, 6.9, "Nieuw online:<br>Stomphorst."], [7.0, 9.2, "Nieuwe website,<br>eigen app erbij."],
              [9.35, 10.4, "Foto kiezen."], [10.5, 12.05, "Naam en<br>omschrijving."], [12.2, 13.95, "En het staat<br>online."], [14.1, 16.7, "Duits en Engels<br>gaan vanzelf."], [16.8, 19.35, "Eén keer invullen,<br>drie talen."]]
    PILLEN = [[14.95, 19.35, 60, 1610, "Deutsch"], [15.35, 19.35, 730, 1610, "English"], [14.2, 19.35, 385, 1690, "Nederlands"]]
    EIND = (19.42, "Wat wilt u zelf<br>kunnen aanpassen?", 21.6)
else:
    PAUZES, DUUR = [(2.2, .3), (5.9, .4), (7.88, .9), (11.5, .3), (14.36, .4), (18.92, .4), (22.5, .5)], 32
    SCENES = [
        dict(b=0, e=2.25, beeld="laptop", v=[dict(maat=[900, 568], rond=14, s=[[0, "pc0"]])]),
        dict(b=2.25, e=5.95, beeld="truck", v=[dict(maat=TEL, s=[[0, "app0"], [4.0, "online"]])]),
        dict(b=5.95, e=7.95, beeld="vakantie", v=[]),
        dict(b=7.95, e=14.4, beeld="salon", v=[dict(maat=SMAL, s=[[0, "boek0"], [9.6, "boek1"], [11.3, "boek2"], [13.0, "boek4"]], t=[[9.3, 160, 362], [11.0, 136, 550], [12.7, 193, 628]])]),
        dict(b=14.4, e=22.55, beeld="kassa", v=[dict(maat=[560, 761], rond=16, s=[[0, "kas0"], [15.9, "kas1"], [18.2, "kas2"]], t=[[17.9, 280, 721]])]),
    ]
    KOPPEN = [[0, 2.15, "Ons laatste project<br>van 2026."], [2.35, 5.85, "Stomphorst<br>staat online."], [6.05, 7.88, "En nu?<br>Eerst vakantie."], [8.05, 11.5, "Daarna: een systeem<br>voor kapsalons."], [11.65, 14.3, "Samen met<br>Hair Invasion."],
              [14.5, 16.72, "Afspraken, agenda<br>en kassa."], [16.8, 18.9, "Met de juiste<br>koppelingen."], [19.1, 22.5, "Straks op<br>twee manieren."]]
    PILLEN = [[19.5, 22.5, 70, 1470, "Eigen systeem"], [21.0, 22.5, 560, 1470, "WordPress-plugin"]]
    EIND = (22.55, "Volg ons, dan ziet u<br>het groeien.", 25.0)


def f(t): return round(t + .25 + sum(p for m, p in PAUZES if m <= t), 3) if t else 0


def font(naam, dikte, pakket):
    data = base64.b64encode(open(f"{NM}/node_modules/@fontsource/{pakket}/files/{pakket}-latin-{dikte}-normal.woff2", "rb").read()).decode()
    return f"@font-face{{font-family:'{naam}';font-weight:{dikte};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


FONTS = font("Bricolage", 600, "bricolage-grotesque") + font("Schibsted", 500, "schibsted-grotesk") + font("Plex", 400, "ibm-plex-sans")
LOGO = open(f"{HIER}/../../logos/riddersoft-logo.svg").read()
for s in SCENES:
    s["b"], s["e"] = f(s["b"]), f(s["e"])
    hoeken = json.load(open(f"{HIER}/beelden/{s['beeld']}.json"))["hoeken"] if s["v"] else []
    for n, v in enumerate(s["v"]):
        v["h"] = hoeken[4 * n:4 * n + 4]; v.setdefault("t", []); v.setdefault("rond", 34)
        v["s"] = [[f(t), x] for t, x in v["s"]]; v["t"] = [[f(t), x, y] for t, x, y in v["t"]]
KOPPEN = [[f(a), f(b), k] for a, b, k in KOPPEN]; PILLEN = [[f(p[0]), f(p[1])] + p[2:] for p in PILLEN]; EB, ET, EU = f(EIND[0]), EIND[1], f(EIND[2])

beeld = lambda n: '<img style="background:#0d1013">' if n == "zwart" else f'<img src="file://{HIER}/schermen/{n}.jpg">'
scenes = "".join(f'<section class="sc"><img class="ach" src="file://{HIER}/beelden/{s["beeld"]}.jpg">' + "".join(
    f'<div class="scherm" style="width:{v["maat"][0]}px;height:{v["maat"][1]}px;border-radius:{v["rond"]}px">' + "".join(beeld(n) for _, n in v["s"])
    + "".join(f'<i class="tik" style="left:{x}px;top:{y}px"></i>' for _, x, y in v["t"]) + '<b class="glans"></b></div>' for v in s["v"]) + "</section>" for s in SCENES)
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden;background:#F1F4F7;color:#16181C;font-family:Schibsted;font-weight:500}
.sc{position:absolute;inset:0;opacity:0;transform-origin:540px 1080px}.ach{position:absolute;width:1080px;height:1920px}
.scherm{position:absolute;left:0;top:0;transform-origin:0 0;overflow:hidden;background:#fff}.scherm img{position:absolute;inset:0;width:100%;height:100%;opacity:0}
.glans{position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.13) 0,rgba(255,255,255,0) 32%)}
.tik{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:rgba(255,138,30,.4);border:2.5px solid rgba(255,138,30,.95);opacity:0}
.merk{position:absolute;left:84px;top:150px;display:flex;align-items:center;gap:18px}.merk svg{width:58px;height:58px}.merk span{font:400 32px Plex}
h1{position:absolute;left:84px;right:40px;top:240px;font:600 88px/1.06 Bricolage;letter-spacing:-.025em;opacity:0}
.pil{position:absolute;height:92px;padding:0 36px;border-radius:24px;background:#fff;box-shadow:0 2px 4px rgba(41,48,61,.08),0 24px 48px -18px rgba(41,48,61,.4);display:flex;align-items:center;font-size:42px;opacity:0}
#eind{position:absolute;inset:0;background:#F1F4F7;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:120px}
#eind .vraag{font:600 88px/1.08 Bricolage;letter-spacing:-.025em;margin-bottom:110px}#eind svg{width:200px;height:200px}#eind .wm{font:400 54px Plex;margin-top:26px}#eind .url{font:600 112px Bricolage;letter-spacing:-.03em;margin-top:44px;color:#2F6FE4}
#weg{position:absolute;inset:0;background:#F1F4F7;opacity:0}"""
JS = """
const S=%s,K=%s,P=%s,EB=%s,EU=%s,DUUR=%s;
const $=q=>[...document.querySelectorAll(q)];
const kl=x=>Math.min(1,Math.max(0,x)),zacht=x=>{x=kl(x);return x*x*(3-2*x)},uit=x=>1-Math.pow(1-kl(x),3);
function matrix(w,h,q){ // rechthoek w x h op de vier hoeken q (linksboven, rechtsboven, rechtsonder, linksonder)
  const [[a,b],[c,d],[e,f],[g,i]]=q,x1=c-e,x2=g-e,x3=a-c+e-g,y1=d-f,y2=i-f,y3=b-d+f-i,n=x1*y2-x2*y1;
  const u=(x3*y2-x2*y3)/n,v=(x1*y3-x3*y1)/n;
  return `matrix3d(${[(c-a+u*c)/w,(d-b+u*d)/w,0,u/w,(g-a+v*g)/h,(i-b+v*i)/h,0,v/h,0,0,1,0,a,b,0,1]})`}
const sc=$('.sc'),h1=$('h1'),pil=$('.pil');
sc.forEach((el,n)=>[...el.querySelectorAll('.scherm')].forEach((d,k)=>{const v=S[n].v[k];d.style.transform=matrix(...v.maat,v.h);v.im=[...d.querySelectorAll('img')];v.tik=[...d.querySelectorAll('.tik')]}));
window.render=t=>{
  S.forEach((s,n)=>{const el=sc[n],o=n?zacht((t-s.b+.25)/.5):1,weg=t>s.e+.3;
    el.style.opacity=weg?0:o;el.style.visibility=o&&!weg?'visible':'hidden';
    el.style.transform=`scale(${1+.035*kl((t-s.b)/(s.e-s.b))})`;
    s.v.forEach(v=>{
      v.s.forEach(([b,x],k)=>{v.im[k].style.opacity=k?zacht((t-b)/(/naam|tekst|app3/.test(x)?.05:.28)):1});
      v.t.forEach(([b],k)=>{const p=(t-b)/.55,i=v.tik[k];i.style.opacity=p<0||p>1?0:Math.min(1,p*6)*(1-zacht((p-.5)*2));i.style.transform=`scale(${.5+.7*uit(p)})`})})});
  K.forEach(([b,e],n)=>{const i=b?uit((t-b)/.4):1,o=1-zacht((t-e+.2)/.25);h1[n].style.opacity=Math.min(i,o);h1[n].style.transform=`translateY(${(1-i)*26}px)`});
  P.forEach((p,n)=>{const i=uit((t-p[0])/.45),o=1-zacht((t-p[1])/.3),el=pil[n];el.style.opacity=Math.min(i,o);el.style.transform=`translateY(${(1-i)*30}px) scale(${.96+.04*i})`});
  const z=zacht((t-EB+.2)/.5);eind.style.opacity=z;eind.style.visibility=z?'visible':'hidden';merk.style.opacity=1-z;
  [...eind.children].forEach((c,n)=>{const i=uit((t-[EB,EU-.5,EU-.3,EU][n])/.6);c.style.opacity=i;c.style.transform=`translateY(${(1-i)*24}px)`});
  weg.style.opacity=zacht((t-DUUR+.9)/.85)};
Promise.all([document.fonts.ready,...$('img[src]').map(i=>i.decode())]).then(()=>{render(0);window.klaar=1});
""" % tuple(json.dumps(x) for x in (SCENES, KOPPEN, PILLEN, EB, EU, DUUR))
open(f"{UIT}/film{NR}.html", "w").write(f"""<!doctype html><meta charset="utf-8"><style>{FONTS}{CSS}</style>{scenes}<div class="merk" id="merk">{LOGO}<span>RidderSoft</span></div>{"".join(f"<h1>{k[2]}</h1>" for k in KOPPEN)}{"".join(f'<div class="pil" style="left:{p[2]}px;top:{p[3]}px">{p[4]}</div>' for p in PILLEN)}
<div id="eind"><div class="vraag">{ET}</div>{LOGO}<div class="wm">RidderSoft</div><div class="url">riddersoft.nl</div></div><div id="weg"></div><script>{JS}</script>""")

# geluid: stem met rustpauzes en zachte muziek eronder
R = 48000
def lees(pad, k): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", pad, "-f", "f32le", "-ac", str(k), "-ar", str(R), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, k)
stem, uit, bron, doel = lees(f"{HIER}/stem{NR}.mp3", 1), np.zeros((DUUR * R, 2), np.float32), 0, int(.25 * R)
for tijd, stil in PAUZES + [(len(stem) / R, 0)]:
    deel = stem[bron:int(tijd * R)].copy(); rand = np.linspace(0, 1, 480, dtype=np.float32)[:, None]
    deel[:480] *= rand; deel[-480:] *= rand[::-1]
    uit[doel:doel + len(deel)] += deel; bron, doel = int(tijd * R), doel + len(deel) + int(stil * R)
t = np.arange(DUUR * R) / R; einde = doel / R; print("stem klaar op", round(einde, 2), "van", DUUR, "eindkaart", EB)
muziek = lees(f"{HIER}/../../music/track.mp3", 2)[:DUUR * R]
uit[:len(muziek)] += muziek * np.interp(t, [0, .4, einde, einde + .8, DUUR - .2, DUUR], [0, .13, .13, .22, 0, 0]).astype(np.float32)[:len(muziek), None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(R), f"{UIT}/geluid{NR}.wav"], input=uit.tobytes(), check=True)
