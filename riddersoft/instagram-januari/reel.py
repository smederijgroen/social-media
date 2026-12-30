"""RidderSoft-reels lasmal (5 jan) en terrarium (23 jan): 1080x1920, 30 fps, stem Ido.
Gebruik: python3 reel.py <las|ter> <map met node_modules/@fontsource> <map met filmframes 0001.jpg...> <uit.html> <uit.wav>
Daarna: node reel.js <uit.html> <map voor frames>, en met ffmpeg samenvoegen. bron/ komt van riddersoft.nl (cases)."""
import base64, json, os, subprocess, sys
import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
WAT, NM, FR, UIT, WAV = sys.argv[1:6]
R = 48000


def font(naam, dikte, pakket):
    data = base64.b64encode(open(f"{NM}/node_modules/@fontsource/{pakket}/files/{pakket}-latin-{dikte}-normal.woff2", "rb").read()).decode()
    return f"@font-face{{font-family:'{naam}';font-weight:{dikte};src:url(data:font/woff2;base64,{data}) format('woff2')}}"


# pauzes: (tijd in opname, extra stilte). koppen: [begin, eind, tekst] in opnametijd. film: [opnametijd, bronseconde]
C = dict(
    las=dict(duur=33.5, fps=30, n=960, eind=24.80, pauzes=[(4.76, .5), (9.45, .3), (12.52, .5), (15.58, .3), (20.54, 1.0), (22.9, .7), (24.78, .3)],
             koppen=[[-1, 2.8, "Deze mal was<br>in Nederland niet<br>online te koop."], [2.9, 4.8, "Dus tekenden<br>we hem zelf."],
                     [4.9, 9.4, "Een deur draait soepel<br>als de scharnieren<br>in lijn staan."], [9.6, 12.5, "Deze mal houdt<br>ze recht."],
                     [12.6, 15.5, "Getekend in 3D,<br>op ware maat."], [15.65, 20.5, "Snijbestanden,<br>stuklijst en bouwfilm<br>uit één model."],
                     [20.6, 22.9, "In negen stappen<br>in elkaar."], [23.0, 24.75, "Iets nodig dat<br>niet te koop is?"]],
             film=[[4.9, 0], [22.9, 31.9]], slot="Wij tekenen het."),
    ter=dict(duur=33.5, fps=24, n=290, eind=23.26, pauzes=[(1.82, .6), (3.52, .2), (5.04, 1.2), (8.04, .3), (9.72, .6), (10.72, 1.1), (12.52, .7), (16.6, .3), (21.24, .3), (23.26, .3)],
             koppen=[[-1, 1.8, "Raad eens wie<br>hier gaat wonen."], [1.95, 3.5, "Een onderkast<br>van eiken."], [3.6, 5.1, "Een frame<br>van staal."],
                     [5.2, 8.0, "Gehard glas, en gaas<br>voor frisse lucht."], [8.15, 9.7, "Anderhalve<br>meter hoog."], [9.8, 10.9, "Weet u het al?"],
                     [10.95, 12.5, "Een panter-<br>kameleon."], [12.7, 16.6, "Eerst gebouwd in 3D,<br>met echte profielmaten."],
                     [16.7, 21.2, "Zaaglijst en glasmaten<br>uit hetzelfde model."], [21.35, 23.2, "Iets bijzonders<br>in gedachten?"]],
             film=[[1.84, .35], [2.7, 1.0], [3.7, 1.5], [5.2, 5.3], [6.5, 6.4], [9.6, 8.7], [10.9, 9.6], [12.5, 11.9]], slot="Wij tekenen het eerst."),
)[WAT]


def na(t):  # opnametijd naar filmtijd
    return round(.25 + t + sum(s for p, s in C["pauzes"] if p <= t), 3) if t >= 0 else -1


def lees(pad, k):
    ruw = subprocess.run(["ffmpeg", "-v", "error", "-i", pad, "-f", "f32le", "-ac", str(k), "-ar", str(R), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(ruw, np.float32).reshape(-1, k)


D, E = C["duur"], na(C["eind"])
stem, uit, bron = lees(f"{HIER}/bron/{WAT}.mp3", 1), np.zeros((int(D * R), 2), np.float32), 0
doel = int(.25 * R)
for tijd, stil in C["pauzes"] + [(len(stem) / R, 0)]:
    deel = stem[bron:int(tijd * R)].copy()
    rand = np.linspace(0, 1, 480, dtype=np.float32)[:, None]
    deel[:480] *= rand; deel[-480:] *= rand[::-1]
    uit[doel:doel + len(deel)] += deel
    bron, doel = int(tijd * R), doel + len(deel) + int(stil * R)
muziek = lees(f"{HIER}/../../music/track.mp3", 2)[:len(uit)].copy()
t = np.arange(len(muziek)) / R
uit[:len(muziek)] += muziek * np.interp(t, [0, .4, D - 3.5, D - 2.2, D - .3, D], [0, .13, .13, .2, 0, 0]).astype(np.float32)[:, None]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(R), WAV], input=uit.tobytes(), check=True)

LOGO = open(f"{HIER}/../../logos/riddersoft-logo.svg").read()
render = f"file://{HIER}/bron/" + ("laspaumellemal" if WAT == "las" else "kameleon-terrarium") + "-render.webp"
CSS = """*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1920px;overflow:hidden;color:#16181C;font-family:Schibsted;font-weight:500}
.merk{position:absolute;left:84px;top:150px;display:flex;align-items:center;gap:18px}.merk svg{width:58px;height:58px}.merk span{font:400 32px Plex}
h1{position:absolute;left:84px;right:70px;top:240px;font:600 84px/1.06 Bricolage;letter-spacing:-.025em;opacity:0}
.v{position:absolute;overflow:hidden}.v img,.v canvas{position:absolute;display:block}
#eind{position:absolute;inset:0;background:#F1F4F7;opacity:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding-bottom:120px}
#eind svg{width:240px;height:240px}#eind .z{font:600 92px/1.05 Bricolage;letter-spacing:-.025em;margin-top:64px}#eind .url{font:600 60px Bricolage;color:#2F6FE4;margin-top:40px}
#weg{position:absolute;inset:0;background:#F1F4F7;opacity:0}
"""
if WAT == "las":
    CSS += """html,body{background:#F1F4F7}#still{left:0;top:600px;width:1080px;height:860px}#still img{height:860px;width:1376px;left:-200px;transform-origin:740px 430px}
#film{left:0;top:600px;width:1080px;height:748px}#film canvas{width:1329px;height:748px;left:0;top:0}
#maat{position:absolute;left:84px;right:84px;top:1400px;display:flex;gap:12px;opacity:0}#maat i{flex:1;height:12px;border-radius:6px;background:#D3DBE4;overflow:hidden}#maat b{display:block;height:100%;width:0;background:#2F6FE4}"""
else:
    vaag = "-webkit-mask-image:linear-gradient(transparent,#000 90px)"
    CSS += f"""html,body{{background:linear-gradient(#b4b4b4 0,#b4b4b4 900px,transparent 900px),linear-gradient(90deg,#e1e1e1,#d9d9d9)}}
#still,#film{{left:-40px;top:470px;width:1160px;height:1450px;{vaag}}}#still img,#film canvas{{width:1160px;height:1450px}}#still img{{transform-origin:600px 690px}}#maat{{display:none}}"""
film = [[na(a), b] for a, b in C["film"]]
koppen = [[na(b), na(e), h] for b, e, h in C["koppen"]]
for k, v in zip(koppen, koppen[1:]):
    k[1] = v[0] - .05  # geen leeg moment tussen twee koppen
koppen[-1][1] = E
STAPPEN = [0, 3.33, 6.67, 10, 13.33, 16.67, 20, 23.33, 26.67, 30]
JS = """
const K=%s,F=%s,E=%s,D=%s,FPS=%s,N=%s,FR=%s,ST=%s,LAS=%s;
const $=q=>[...document.querySelectorAll(q)],kl=x=>Math.min(1,Math.max(0,x)),zacht=x=>{x=kl(x);return x*x*(3-2*x)},uit=x=>1-Math.pow(1-kl(x),3);
const h1=$('h1'),cv=document.querySelector('canvas'),cx=cv.getContext('2d'),balk=$('#maat b'),A=F[0][0],Z=F[F.length-1][0];
let laatste=-1;
function bron(t){if(t<=A)return F[0][1];for(let i=1;i<F.length;i++)if(t<=F[i][0]){const [a,b]=F[i-1],[c,d]=F[i];return b+(d-b)*(t-a)/(c-a)}return F[F.length-1][1]}
window.render=async t=>{
  const s=bron(t),nr=Math.min(N,1+Math.round(s*FPS));
  if(nr!==laatste){const im=new Image();im.src=FR+String(nr).padStart(4,'0')+'.jpg';await im.decode();cv.width=im.width;cv.height=im.height;cx.drawImage(im,0,0);laatste=nr}
  const f=Math.min(zacht((t-A+.15)/.4),1-zacht((t-Z-(LAS?.5:0))/.5));
  film.style.opacity=LAS?f:(t<Z?zacht((t-A+.15)/.4):1-zacht((t-Z)/.4));still.style.opacity=LAS?1-zacht((t-A+.15)/.4)*(1-zacht((t-Z-.5)/.5)):(t<A+1?1-zacht((t-A+.15)/.4):(t>=Z?1:0));
  const p=t<A+1?t/6:(t-Z)/(E-Z);document.querySelector('#still img').style.transform=`scale(${t<A+1?1+.05*p:1+(LAS?.1:.28)*zacht(kl(p))})`;
  if(LAS){maat.style.opacity=f;balk.forEach((b,i)=>b.style.width=100*kl((s-ST[i])/(ST[i+1]-ST[i]))+'%%')}
  K.forEach(([b,e],n)=>{const i=b>0?uit((t-b)/.35):1,o=1-zacht((t-e+.1)/.2);h1[n].style.opacity=Math.min(i,o);h1[n].style.transform=`translateY(${(1-i)*22}px)`});
  const z=zacht((t-E+.1)/.45);eind.style.opacity=z;[...eind.children].forEach((c,n)=>{const i=uit((t-E-.05-n*.35)/.5);c.style.opacity=i;c.style.transform=`translateY(${(1-i)*24}px)`});
  weg.style.opacity=zacht((t-D+.6)/.55)};
Promise.all([document.fonts.ready,...$('img').map(i=>i.decode())]).then(()=>render(0)).then(()=>window.klaar=1);window.DUUR=D;
""" % tuple(json.dumps(x) for x in (koppen, film, E, D, C["fps"], C["n"], f"file://{os.path.abspath(FR)}/", STAPPEN, WAT == "las"))
FONTS = font("Bricolage", 600, "bricolage-grotesque") + font("Schibsted", 500, "schibsted-grotesk") + font("Plex", 400, "ibm-plex-sans")
open(UIT, "w").write(f"""<!doctype html><meta charset="utf-8"><style>{FONTS}{CSS}</style><div class="v" id="still"><img src="{render}"></div><div class="v" id="film"><canvas></canvas></div>
<div id="maat">{'<i><b></b></i>' * 9}</div><div class="merk">{LOGO}<span>RidderSoft</span></div>{''.join(f'<h1>{k[2]}</h1>' for k in koppen)}
<div id="eind">{LOGO}<div class="z">{C['slot']}</div><div class="url">riddersoft.nl</div></div><div id="weg"></div><script>{JS}</script>""")
print(WAT, "stem eindigt", na(len(stem) / R), "eindkaart", E, "duur", D)
