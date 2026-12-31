"""Beeld op de laptop (1600x1000) en de telefoon (560x1180) voor de Blender-reel. window.render(t), t = tijd in de reel.
Gebruik: python3 schermen.py <map met node_modules> <laptop.html> <telefoon.html>"""
import sys
from basis import *
NM, L, T = sys.argv[1:4]
import base64, os
def echt(n): return f'<img style="width:100%;height:100%;object-fit:cover;display:block" src="data:image/jpeg;base64,{base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto", n+".jpg"), "rb").read()).decode()}">'
P3 = ["vaas", "lantaarn", "plant"]
JS = """
const $=i=>document.getElementById(i),cl=x=>Math.min(1,Math.max(0,x));
const e=(t,a,d=.45)=>1-Math.pow(1-cl((t-a)/d),3), io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const K=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){const p=io((t-k[i-1][0])/(k[i][0]-k[i-1][0])),a=k[i-1][1],b=k[i][1];return a.map((v,j)=>v+(b[j]-v)*p)}return k[k.length-1][1]};
const op=(el,o)=>{el.style.opacity=o;el.style.visibility=o<.004?'hidden':'visible'};
const typ=(s,t,a,cps)=>s.slice(0,Math.max(0,Math.floor((t-a)*cps)));
const C='<span class="cur" style="width:6px;height:.95em;vertical-align:-.14em;margin-left:4px"></span>';
const druk=(t,a)=>1-.08*Math.sin(Math.PI*cl((t-a)/.28));
"""
lorem = "Wij heten u van harte welkom op de website van ons bedrijf. Klik op de knoppen hierboven voor meer informatie. Deze pagina wordt binnenkort bijgewerkt. "
def prod(i, x): return f'<div class="abs" id="p{i}" style="left:{x}px;top:250px;width:470px"><div style="height:380px;border-radius:24px;overflow:hidden">{echt(P3[i])}</div><div class="kop" id="pn{i}" style="font-size:46px;margin-top:22px">Uw product</div><div class="knop" id="pk{i}" style="width:300px;height:80px;font-size:36px;margin-top:18px">In winkelmand</div></div>'
kol = lambda x, n, k: f'<div class="abs" style="left:{x}px;top:150px;width:470px;height:900px;background:#F1F4F7;border-radius:26px;padding:30px"><b class="kop" style="font-size:44px">{n}</b>' + '<div style="height:150px;background:#fff;border-radius:20px;margin-top:24px;padding:36px 30px"><div style="width:260px;height:22px;border-radius:11px;background:#C9D2DC"></div><div style="width:170px;height:22px;border-radius:11px;background:#E3E8EE;margin-top:22px"></div></div>' * k + '</div>'
open(L, "w").write(f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{face(NM)}{BASIS}
html,body{{width:1600px;height:1000px;background:#fff}}.cur{{display:inline-block;background:#2F6FE4}}
.lg{{position:absolute;inset:0;overflow:hidden;background:#fff}}
#oud{{background:#d4d0c8;font-family:'Liberation Serif',serif;color:#222}}#oud .h{{background:#5b6675;color:#f3ecd0;text-align:center;font-size:92px;font-weight:700;padding:26px 0;border-bottom:8px ridge #bbb}}
#oud .m{{display:flex;gap:8px;padding:14px}}#oud .m b{{flex:1;font:700 32px 'Liberation Sans',Arial;background:#c3c3c3;border:5px outset #eee;text-align:center;padding:14px 0}}
#oud .k{{display:flex;gap:20px;padding:8px 20px}}#oud .k div{{flex:1;font-size:32px;line-height:1.22;background:#efece2;border:2px solid #999;padding:18px}}#oud h4{{font-size:42px;text-decoration:underline;margin-bottom:8px}}
.nav{{left:60px;right:60px;top:44px;display:flex;justify-content:space-between;align-items:center;font-size:36px;font-weight:500;color:#4E5D6E}}.nav .kop{{font-size:50px;color:#16181C}}
</style><body>
<div class="lg" id="site"><div class="abs nav"><span class="kop pop" data-t="5.2">Uw bedrijf</span><span class="pop" data-t="5.35">Home &nbsp; &nbsp; Over ons &nbsp; &nbsp; Contact</span></div>
<div class="abs kop" id="hero" style="left:60px;top:240px;width:760px;font-size:116px;line-height:1.02"></div><div class="abs knop pop" data-t="5.6" style="left:60px;top:680px;width:480px;height:108px;font-size:46px;background:#A7492A">Neem contact op</div>
<div class="abs" id="fb" style="overflow:hidden;border:7px solid #2F6FE4;border-radius:22px">{echt("stoel")}</div></div>
<div class="lg" id="shop"><div class="abs nav"><span class="kop">Uw winkel</span><span style="display:flex;gap:12px;align-items:center">{mand(66)}<b id="aantal" style="width:66px;height:66px;border-radius:50%;background:#2F6FE4;color:#fff;display:flex;align-items:center;justify-content:center;font-size:40px">0</b></span></div>
<div class="abs" style="left:60px;top:145px;font-size:42px;color:#4E5D6E">Alles op een rij</div>{prod(0,60)}{prod(1,565)}{prod(2,1070)}</div>
<div class="lg" id="crm"><div class="abs nav"><span class="kop">Klanten en aanvragen</span></div>{kol(60,"Nieuw",1)}{kol(565,"Offerte",2)}{kol(1070,"Akkoord",1)}</div>
<div class="abs schaduw" id="kk" style="background:#fff;border:7px solid #2F6FE4;border-radius:30px;overflow:hidden"><div class="abs" id="kin" style="left:0;top:0;width:1200px;padding:56px 64px">
<div style="display:flex;gap:34px;align-items:center"><div class="kop" style="width:140px;height:140px;border-radius:50%;background:#F7F3EC;color:#A7492A;display:flex;align-items:center;justify-content:center;font-size:66px">V</div><div><div class="kop" style="font-size:82px">Voorbeeldklant</div><div style="font-size:42px;color:#4E5D6E">Nieuwe aanvraag via uw website</div></div></div>
<div style="display:flex;gap:70px;margin-top:44px;font-size:44px;font-weight:500;color:#4E5D6E;border-bottom:4px solid #E3E8EE"><span style="color:#16181C;border-bottom:8px solid #2F6FE4;padding-bottom:18px">Gegevens</span><span>Offertes</span><span>Afspraken</span><span>Notities</span></div>
<div style="margin-top:36px;background:#F1F4F7;border-radius:24px;padding:32px 38px;font-size:54px">Kunt u mij terugbellen?</div><div id="bel" class="pil kop" style="margin-top:36px;background:#EE8A3C;height:130px;padding:0 54px;font-size:62px">Vandaag terugbellen</div></div></div>
<div class="lg" id="eind" style="text-align:center"><div class="abs" style="left:660px;top:120px;width:280px">{logo("lg")}</div><div class="abs kop" style="left:0;right:0;top:500px;font-size:190px">riddersoft.nl</div></div>
<div class="lg" id="oud"><div class="h">Welkom op onze website!</div><div class="m"><b>Home</b><b>Nieuws</b><b>Info</b><b>Foto's</b><b>Links</b><b>Archief</b><b>Contact</b></div><div class="k"><div><h4>Nieuws</h4>{lorem*4}</div><div style="flex:1.5"><h4>Over ons bedrijf</h4>{lorem*7}</div><div><h4>Links</h4>{lorem*4}</div></div><div class="abs" id="sel" style="left:0;top:0;width:100%;background:#2F6FE4;mix-blend-mode:multiply;opacity:.8"></div></div>
<div class="abs" id="muis" style="left:0;top:0;transform-origin:0 0">{PIJL}</div>
<script>{JS}
window.render=t=>{{op($('oud'),t<3.0?1:0);$('sel').style.height=cl((t-1.0)/.6)*100+'%';
op($('site'),t<7.2||(t>=18.6&&t<21.4)?1:0);op($('shop'),t>=7.2&&t<14.6?1:0);op($('crm'),t>=14.6&&t<18.6?1:0);op($('eind'),t>=21.4?1:0);
const s=t>10?99:t;document.querySelectorAll('.pop').forEach(x=>{{const p=e(s,+x.dataset.t,.35);x.style.opacity=p}});
$('hero').innerHTML=typ('Welkom,|fijn dat|u er bent',s,4.3,26).replace(/\\|/g,'<br>')+(s>4.2&&s<5.5?C:'');
const f=K(s,[[3.5,[860,240,20,20]],[4.2,[860,200,680,640]]]);op($('fb'),s>3.5?1:0);Object.assign($('fb').style,{{left:f[0]+'px',top:f[1]+'px',width:f[2]+'px',height:f[3]+'px'}});
for(let i=0;i<3;i++){{const p=e(t,7.0+i*.14,.45);$('p'+i).style.transform=`translateY(${{(1-p)*90}}px)`;$('p'+i).style.opacity=p}}
$('pk0').textContent=t<9.1?'In winkelmand':'Online betalen';$('pk0').style.background=t<9.1?'#16181C':'#2F6FE4';$('pk0').style.transform=`scale(${{druk(t,8.4)*druk(t,9.9)}})`;$('aantal').textContent=t<8.6?'0':'1';$('aantal').style.transform=`scale(${{1+.5*Math.sin(Math.PI*cl((t-8.6)/.4))}})`;
$('pn2').textContent=t<13.4?'Uw product':'Nieuw binnen';
const c=K(t,[[15.0,[90,240,410,150]],[15.6,[170,130,1270,800]]]);op($('kk'),t>=14.6&&t<18.6?e(t,14.75,.3):0);Object.assign($('kk').style,{{left:c[0]+'px',top:c[1]+'px',width:c[2]+'px',height:c[3]+'px'}});op($('kin'),e(t,15.35,.35));const b=e(t,16.5,.4);$('bel').style.opacity=b;$('bel').style.transform=`scale(${{.75+.25*b}})`;$('bel').style.transformOrigin='left center';
const m=K(t,[[3.3,[700,900]],[3.5,[870,250]],[4.2,[1535,835]],[5.0,[1500,930]],[7.4,[900,900]],[8.3,[260,830]],[9.2,[420,890]],[9.8,[250,830]]]);$('muis').style.transform=`translate(${{m[0]-20}}px,${{m[1]-14}}px) scale(1.7)`;op($('muis'),t>3.3&&t<14.6&&!(t>5.6&&t<7.2)?1:0)}};render(0);</script></body></html>""")
open(T, "w").write(f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{face(NM)}{BASIS}
html,body{{width:560px;height:1180px;background:#fff}}.cur{{display:inline-block;background:#2F6FE4}}.lab{{font-size:34px;color:#4E5D6E}}</style><body>
<div class="abs" id="cms" style="inset:0;background:#fff"><div class="abs kop" style="left:36px;top:104px;font-size:56px">Product</div><div class="abs pil" id="stat" style="right:32px;top:104px;height:70px;padding:0 26px;font-size:34px"></div>
<div class="abs lab" style="left:36px;top:220px">Titel</div><div class="abs" id="veld" style="left:32px;right:32px;top:272px;height:106px;border:4px solid #2F6FE4;border-radius:22px;font-size:46px;font-weight:500;line-height:96px;padding-left:24px;white-space:nowrap"></div>
<div class="abs lab" style="left:36px;top:420px">Foto</div><div class="abs" style="left:32px;right:32px;top:472px;height:330px;border-radius:26px;overflow:hidden">{echt("plant")}</div>
<div class="abs knop" id="live" style="left:32px;right:32px;top:864px;height:124px;font-size:52px">Live zetten</div><div class="abs lab" id="lt" style="left:0;right:0;top:1020px;text-align:center;font-size:36px">Staat op uw website</div></div>
<div class="abs" id="bel" style="inset:0;background:#F7F3EC"><div class="abs kop" style="left:36px;top:110px;font-size:60px">Vandaag</div><div class="abs schaduw" style="left:32px;right:32px;top:220px;background:#fff;border-radius:30px;padding:36px"><div class="kop" style="font-size:50px">Voorbeeldklant</div><div class="lab" style="margin-top:8px">Aanvraag via uw website</div><div class="pil kop" style="background:#EE8A3C;height:92px;padding:0 32px;font-size:42px;margin-top:28px">Terugbellen</div></div>
<div class="abs schaduw" style="left:32px;right:32px;top:580px;background:#fff;border-radius:30px;padding:36px"><div class="kop" style="font-size:50px">Nieuwe bestelling</div><div class="lab" style="margin-top:8px">Betaald</div></div></div>
<div class="abs" style="left:205px;top:26px;width:150px;height:42px;border-radius:21px;background:#0c0d0f"></div>
<script>{JS}window.render=t=>{{op($('cms'),t<14.6?1:0);op($('bel'),t>=14.6?1:0);const L=t>=13.3;const wis='Uw product'.slice(0,10-Math.floor(cl((t-11.2)/.4)*10));
$('veld').innerHTML=(t<11.65?wis:typ('Nieuw binnen',t,11.65,12))+(t<12.9?C:'');$('stat').innerHTML=L?'{check("#2F6FE4",34,3.2)} Live':'Concept';$('stat').style.background=L?'#DCE7FB':'#F7F3EC';$('stat').style.color=L?'#1F55B8':'#A7492A';$('live').style.transform=`scale(${{druk(t,13.15)}})`;$('live').style.background=t>13.15&&t<13.35?'#2F6FE4':'#16181C';op($('lt'),e(t,13.5,.3))}};render(0);</script></body></html>""")
