"""Reel 'Compleet opnieuw beginnen?' 1080x1920, 25 s, 30 fps. Beeld loopt op window.render(t).
Gebruik: python3 reel.py <map met node_modules> <uit.html>"""
import sys
from basis import *
NM, UIT = sys.argv[1], sys.argv[2]
CSS = BASIS + """
html,body{width:1080px;height:1920px;background:#fff}
#bg{position:absolute;inset:0}
.t{position:absolute;left:70px;right:70px;top:250px;height:250px;display:flex;align-items:flex-end;font-size:104px;line-height:1.02;opacity:0}
#oud{left:40px;top:560px;width:1000px;height:960px;background:#d4d0c8;border:4px outset #eee;font-family:'Liberation Serif','Times New Roman',serif;color:#222;overflow:hidden}
#oud .h{background:#5b6675;color:#f3ecd0;text-align:center;font-size:62px;font-weight:700;padding:22px 0;border-bottom:6px ridge #bbb}
#oud .m{display:flex;gap:6px;padding:10px}#oud .m b{flex:1;font:700 22px 'Liberation Sans',Arial;background:#c3c3c3;border:4px outset #eee;text-align:center;padding:12px 0}
#oud .k{display:flex;gap:16px;padding:8px 14px}#oud .k div{flex:1;font-size:25px;line-height:1.2;background:#efece2;border:2px solid #999;padding:14px}
#oud h4{font-size:32px;text-decoration:underline;margin-bottom:8px}
#sel{left:0;top:0;width:100%;background:#2F6FE4;mix-blend-mode:multiply;opacity:.8}
#toets{left:370px;top:1330px;width:340px;height:170px;border-radius:30px;background:#fff;border:3px solid #C9D2DC;font-size:58px;display:flex;align-items:center;justify-content:center}
#br{left:60px;top:560px;width:960px;height:940px;background:#fff;border-radius:30px;overflow:hidden}
#br .bar{left:0;top:0;width:100%;height:58px;background:#F1F4F7;display:flex;align-items:center;gap:12px;padding-left:28px}
#br .bar i{width:17px;height:17px;border-radius:50%;background:#C9D2DC}
.nav{left:40px;right:40px;top:82px;height:60px;display:flex;align-items:center;justify-content:space-between;font-size:30px;font-weight:500}
.nav .kop{font-size:38px}.nav span.i{display:inline-block;margin-left:34px;color:#4E5D6E}
.kaart{position:absolute;width:426px;height:356px}
.kaart .f{height:216px;border-radius:18px;overflow:hidden}.kaart b{display:block;font-size:34px;margin-top:12px;white-space:nowrap}
.kaart .knop{height:56px;font-size:28px;margin-top:10px;width:250px}
#mandje{display:flex;align-items:center;gap:8px;font-size:34px}
#tel{left:548px;top:545px;width:478px;height:985px;border-radius:64px;background:#16181C;padding:14px}
#tel .in{position:relative;width:100%;height:100%;border-radius:52px;background:#fff;overflow:hidden}
.lab{font-size:28px;color:#4E5D6E}.veld{border:3px solid #C9D2DC;border-radius:16px;height:84px;display:flex;align-items:center;padding:0 18px;font-size:33px;font-weight:500;white-space:nowrap}
#form{left:160px;top:760px;width:760px;height:560px;background:#fff;border-radius:28px;padding:40px 44px}
.kol{position:absolute;top:100px;width:276px;height:800px;background:#F1F4F7;border-radius:20px;padding:20px}
.kol b{font-size:34px}.kol i{display:block;height:120px;border-radius:14px;background:#fff;margin-top:20px;position:relative}
.kol i:before,.kol i:after{content:'';position:absolute;left:18px;height:16px;border-radius:8px;background:#D9E0E8;top:32px;width:150px}.kol i:after{top:68px;width:100px}
#blk{background:#fff;overflow:hidden;border:6px solid #2F6FE4;z-index:20}
.hoek{position:absolute;width:26px;height:26px;background:#fff;border:6px solid #2F6FE4;z-index:21;margin:-13px 0 0 -13px}
#muis{z-index:40;left:0;top:0}
.mini{position:absolute;width:460px;height:400px;background:#fff;border-radius:26px;overflow:hidden}
.mini .wat{position:absolute;left:28px;top:24px;font-size:46px}
.streep{position:absolute;background:#D9E0E8;border-radius:9px}
#eind{inset:0;text-align:center}
.cur{display:inline-block;background:#2F6FE4}
"""
def kaart(i, x, y):
    return f'<div class="kaart" id="p{i}" style="left:{x}px;top:{y}px"><div class="f">{foto(i)}</div><b class="kop" id="pn{i}">Uw product</b><div class="knop" id="pk{i}">In winkelmand</div></div>'
def st(x, y, w, h, extra=""): return f'<div class="streep" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"></div>'
lorem = "Wij heten u van harte welkom op de website van ons bedrijf. Klik op de knoppen hierboven voor meer informatie. Deze pagina wordt binnenkort bijgewerkt. "
mini = [
 ("Website", 60, 560, f'<div class="abs" style="left:28px;right:28px;top:110px;height:170px;border-radius:14px;overflow:hidden">{foto(0)}</div>' + st(28, 304, 280, 24, "background:#16181C") + st(28, 344, 190, 18)),
 ("Webshop", 560, 560, "".join(f'<div class="abs" style="left:{28+210*i}px;top:110px;width:194px;height:170px;border-radius:14px;overflow:hidden">{foto(i+1)}</div>' + st(28+210*i, 304, 130, 20) + st(28+210*i, 340, 194, 34, "background:#16181C;border-radius:17px") for i in (0, 1))),
 ("CMS", 60, 1040, '<div class="abs veld kop" style="left:28px;right:28px;top:110px;height:74px;font-size:30px">Nieuw in de winkel</div>' + f'<div class="abs" style="left:28px;width:190px;top:204px;height:168px;border-radius:14px;overflow:hidden">{foto(0)}</div>' + '<div class="abs knop" style="right:28px;top:310px;width:180px;height:62px;font-size:28px">Live zetten</div>'),
 ("CRM", 560, 1040, "".join(f'<div class="abs" style="left:28px;right:28px;top:{110+92*i}px;height:76px;border-radius:14px;background:#F1F4F7"></div><div class="abs" style="left:44px;top:{126+92*i}px;width:44px;height:44px;border-radius:50%;background:{k}"></div>' + st(108, 139+92*i, w, 18, "background:#B9C5D1") for i, (k, w) in enumerate([("#EE8A3C", 230), ("#4E5D6E", 180), ("#C9B79C", 210)]))),
]
MIN = "".join(f'<div class="mini schaduw" data-i="{i}" style="left:{x}px;top:{y}px"><div class="wat kop">{n}</div>{h}</div>' for i, (n, x, y, h) in enumerate(mini))
HTML = f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{face(NM)}{CSS}</style><body><div id="bg"></div>
<div class="t kop" data-a="0" data-b="1.75">Compleet opnieuw beginnen?</div>
<div class="t kop" data-a="1.95" data-b="5.4">Uw nieuwe<br>website</div>
<div class="t kop" data-a="5.5" data-b="8.8">Met een webshop<br>op maat</div>
<div class="t kop" data-a="8.9" data-b="12.8">Zelf aanpassen,<br>ook op uw telefoon</div>
<div class="t kop" data-a="12.9" data-b="17.2">Elke aanvraag<br>op één plek</div>
<div class="t kop" data-a="17.3" data-b="19.55">Alles werkt samen</div>

<div class="abs" id="oud"><div class="h">Welkom op onze website!</div>
<div class="m"><b>Home</b><b>Nieuws</b><b>Info</b><b>Foto's</b><b>Links</b><b>Archief</b><b>Contact</b></div>
<div class="k"><div><h4>Nieuws</h4>{lorem*3}</div><div style="flex:1.5"><h4>Over ons bedrijf</h4>{lorem*5}</div><div><h4>Links</h4>{lorem*3}</div></div><div class="abs" id="sel"></div></div>

<div class="abs schaduw" id="br"><div class="abs bar"><i></i><i></i><i></i></div>
 <div id="site">
  <div class="abs nav" id="nav1"><span class="kop pop" data-t="4.0">Uw bedrijf</span><span><span class="i pop" data-t="4.1">Home</span><span class="i pop" data-t="4.2">Over ons</span><span class="i pop" data-t="4.3">Contact</span></span></div>
  <div class="abs kop" id="hero" style="left:40px;top:180px;font-size:84px;line-height:1.04;width:880px"></div>
  <div class="abs knop pop" id="heroK" data-t="4.45" style="left:40px;top:378px;width:360px;height:78px;font-size:34px;background:#A7492A">Neem contact op</div>
 </div>
 <div id="shop">
  <div class="abs nav"><span class="kop">Uw winkel</span><span id="mandje">{mand()}<b id="aantal" class="pil" style="background:#2F6FE4;color:#fff;width:48px;height:48px;justify-content:center;font-size:30px">0</b></span></div>
  {kaart(0,40,164)}{kaart(1,494,164)}{kaart(2,40,560)}{kaart(3,494,560)}
 </div>
 <div id="crm"><div class="kol" style="left:30px"><b class="kop">Nieuw</b><i style="opacity:0"></i><i></i><i></i></div><div class="kol" style="left:342px"><b class="kop">Offerte</b><i></i><i></i></div><div class="kol" style="left:654px"><b class="kop">Akkoord</b><i></i></div></div>
</div>

<div class="abs" id="tel"><div class="in">
 <div class="abs kop" style="left:28px;top:44px;font-size:40px">Product</div>
 <div class="abs pil" id="stat" style="right:26px;top:40px;height:58px;padding:0 24px;font-size:28px"></div>
 <div class="abs lab" style="left:28px;top:134px">Titel</div><div class="abs veld" id="veld" style="left:26px;right:26px;top:176px"></div>
 <div class="abs lab" style="left:28px;top:292px">Foto</div>
 <div class="abs knop" id="live" style="left:26px;right:26px;top:660px;height:92px;font-size:38px">Live zetten</div>
 <div class="abs lab" id="liveT" style="left:26px;right:26px;top:776px;text-align:center;opacity:0">Staat op uw website</div>
</div></div>

<div class="abs schaduw" id="form"><div class="kop" style="font-size:52px;margin-bottom:26px">Contact</div><div class="lab">Naam</div><div class="veld" style="margin:8px 0 22px">Voorbeeldklant</div><div class="lab">Uw vraag</div><div class="veld" id="vraag" style="margin:8px 0 30px"></div><div class="knop" id="stuur" style="width:300px;height:84px;font-size:36px">Versturen</div></div>

<svg class="abs" id="pad" style="inset:0" width="1080" height="1920"><path id="loop" d="M290 760 H790 V1240 H290 Z" fill="none" stroke="#2F6FE4" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/></svg>
<div id="minis">{MIN}</div>
<div class="abs schaduw" id="blk"><div class="abs" id="bF" style="inset:0">{foto(0)}</div>
 <div class="abs" id="bE" style="inset:0;display:flex;align-items:center;justify-content:center;background:#fff"><svg viewBox="0 0 24 24" width="80"><path d="M3 6h18v12H3z M3 6.5l9 6.5 9-6.5" fill="none" stroke="#2F6FE4" stroke-width="1.6" stroke-linejoin="round"/></svg></div>
 <div class="abs" id="bK" style="left:0;top:0;width:868px;height:748px;padding:44px">
  <div style="display:flex;gap:26px;align-items:center"><div style="width:104px;height:104px;border-radius:50%;background:#F7F3EC;display:flex;align-items:center;justify-content:center;font-size:48px;color:#A7492A" class="kop">V</div><div><div class="kop" style="font-size:56px">Voorbeeldklant</div><div style="font-size:32px;color:#4E5D6E">Nieuwe aanvraag via uw website</div></div></div>
  <div style="display:flex;justify-content:space-between;margin-top:40px;font-size:34px;font-weight:500;border-bottom:3px solid #E3E8EE;color:#4E5D6E"><span style="color:#16181C;border-bottom:6px solid #2F6FE4;padding-bottom:16px">Gegevens</span><span>Offertes</span><span>Afspraken</span><span>Notities</span></div>
  <div style="margin-top:36px;background:#F1F4F7;border-radius:20px;padding:30px;font-size:40px">Kunt u mij terugbellen?</div>
  <div id="bel" class="pil kop" style="margin-top:40px;background:#EE8A3C;color:#16181C;height:112px;padding:0 44px;font-size:48px">Vandaag terugbellen</div>
 </div></div>
<div class="hoek"></div><div class="hoek"></div><div class="hoek"></div><div class="hoek"></div>
<div class="abs kop schaduw" id="toets">Delete</div>
<div class="abs" id="muis">{PIJL}</div>

<div class="abs" id="eind">
 <div class="abs" id="eL" style="left:440px;top:440px;width:200px">{logo("lg")}</div>
 <div class="abs kop" id="eK" style="left:0;right:0;top:690px;font-size:108px">Vertel ons uw idee</div>
 <div class="abs kop" id="eU" style="left:0;right:0;top:860px;font-size:140px;color:#16181C;white-space:nowrap"><span id="eT"></span><span class="cur" id="eC" style="width:14px;height:118px;vertical-align:-14px;margin-left:12px"></span></div>
 <div class="abs" id="eP" style="left:0;right:0;top:1100px;font-size:42px;color:#4E5D6E;line-height:1.45">Website vanaf €995 eenmalig, excl. btw<br>Webshop en CRM voor een vaste prijs</div>
</div>
<div class="abs cur" id="cur" style="z-index:35"></div>
<script>
const $=i=>document.getElementById(i),cl=x=>Math.min(1,Math.max(0,x));
const e=(t,a,d=.45)=>1-Math.pow(1-cl((t-a)/d),3), io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const K=(t,k)=>{{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0]){{const p=io((t-k[i-1][0])/(k[i][0]-k[i-1][0])),a=k[i-1][1],b=k[i][1];return Array.isArray(a)?a.map((v,j)=>v+(b[j]-v)*p):a+(b-a)*p}}return k[k.length-1][1]}};
const vis=(t,a,b,d=.25)=>e(t,a,d)*(1-e(t,b-d,d)), op=(el,o)=>{{el.style.opacity=o;el.style.visibility=o<.004?'hidden':'visible'}};
const typ=(s,t,a,cps)=>s.slice(0,Math.max(0,Math.floor((t-a)*cps)));
const C='<span class="cur" style="width:6px;height:.95em;vertical-align:-.14em;margin-left:4px"></span>';
const druk=(t,a)=>1-.08*Math.sin(Math.PI*cl((t-a)/.28));
const DUR=25;
const RB=[[2.1,[100,1480,12,12]],[2.95,[100,1050,880,410]],[5.4,[100,1050,880,410]],[6.0,[100,724,426,216]],[8.95,[100,724,426,216]],[9.5,[588,900,398,280]],[12.8,[588,900,398,280]]];
const RC=[[14.35,[160,760,760,560]],[14.75,[320,860,420,280]],[15.1,[110,740,236,120]],[15.45,[110,740,236,120]],[15.95,[100,690,880,680]],[17.2,[100,690,880,680]]];
window.render=t=>{{
 const z=t<5.4?'#FFFFFF':t<8.8?'#F7F3EC':t<12.8?'#F1F4F7':t<17.2?'#F7F3EC':t<19.7?'#F1F4F7':'#FFFFFF'; $('bg').style.background=t<1.45?'#F1F4F7':z;
 document.querySelectorAll('.t').forEach(x=>{{const a=+x.dataset.a,b=+x.dataset.b;const p=a?e(t,a,.4):1;op(x,p*(1-e(t,b-.2,.2)));x.style.transform=`translateY(${{(1-p)*36}}px)`}});
 // 1 oud
 op($('oud'),t<1.55?1:0); const s=cl((t-.2)/.5),w=io(cl((t-1.22)/.3)); $('sel').style.height=(s*100)+'%'; $('oud').style.clipPath=`inset(0 0 ${{w*100}}% 0)`;
 op($('toets'),e(t,.75,.25)*(1-e(t,1.4,.2))); const dr=cl(1-Math.abs(t-1.17)/.13); $('toets').style.transform=`translateY(${{(1-e(t,.75,.3))*80+dr*12}}px) scale(${{1-dr*.06}})`; $('toets').style.background=dr>.4?'#DCE7FB':'#fff';
 // browser
 const b=e(t,1.95,.45)*(1-e(t,17.2,.3)); op($('br'),b); $('br').style.transform=`translateY(${{(1-e(t,1.95,.45))*60}}px)`;
 op($('site'),t<5.4?1:1-e(t,5.4,.25)); op($('shop'),e(t,5.6,.35)*(1-e(t,14.4,.3))); op($('crm'),e(t,14.55,.35));
 document.querySelectorAll('.pop').forEach(x=>{{const p=e(t,+x.dataset.t,.35);x.style.opacity=p;x.style.transform=`translateY(${{(1-p)*-24}}px)`}});
 $('hero').innerHTML=typ('Welkom,|fijn dat u er bent',t,2.95,24).replace('|','<br>')+(t>2.9&&t<4.4?C:'');
 for(let i=1;i<4;i++){{const p=e(t,5.75+i*.13,.45);$('p'+i).style.opacity=p;$('p'+i).style.transform=`translateY(${{(1-p)*70}}px)`}}
 op($('p0').querySelector('.f'),t>8.95?1:0); op($('pn0'),e(t,5.9,.3)); op($('pk0'),e(t,6,.3));
 const pk=$('pk0'); pk.textContent=t<7.75?'In winkelmand':'Online betalen'; pk.style.background=t<7.75?'#16181C':'#2F6FE4'; pk.style.transform=`scale(${{druk(t,7.1)*druk(t,8.25)}})`;
 const n=$('aantal'); n.textContent=t<7.35?'0':'1'; n.style.transform=`scale(${{1+.5*Math.sin(Math.PI*cl((t-7.35)/.4))}})`;
 $('pn0').textContent=t<11.95?'Uw product':'Nieuw in de winkel'; $('pn0').style.background=(t>11.95&&t<12.8)?'#DCE7FB':'none'; 
 // telefoon
 const ty=t<11?(1-e(t,8.95,.55))*1400:io(cl((t-12.75)/.45))*1400; $('tel').style.transform=`translateY(${{ty}}px)`; op($('tel'),(t>8.9&&t<13.3)?1:0);
 const L=t>=11.85, wis='Uw product'.slice(0,Math.max(0,10-Math.floor(cl((t-9.7)/.35)*10)));
 $('veld').innerHTML=(t<10.1?wis:typ('Nieuw in de winkel',t,10.1,16))+(t<11.4?C:''); $('veld').style.borderColor=t>9.6&&t<11.4?'#2F6FE4':'#C9D2DC';
 $('stat').innerHTML=L?'{check("#2F6FE4",30,3.2)} Live':'Concept'; $('stat').style.background=L?'#DCE7FB':'#F7F3EC'; $('stat').style.color=L?'#1F55B8':'#A7492A';
 $('live').style.transform=`scale(${{druk(t,11.7)}})`; op($('liveT'),e(t,11.95,.3));
 // formulier
 const f=e(t,13.0,.45); op($('form'),f*(t<14.36?1:0)); $('form').style.transform=`translateY(${{(1-f)*80}}px)`; $('vraag').innerHTML=typ('Kunt u mij terugbellen?',t,13.2,32)+(t<14?C:''); $('stuur').style.transform=`scale(${{druk(t,14.1)}})`;
 // blok
 const an=t>=14.3, r=an?K(t,RC):K(t,RB), o=an?1-e(t,17.2,.3):(t>2.1&&t<13.2?1:0); const B=$('blk'); if(!an&&t>12.75)r[1]+=ty; op(B,o);
 B.style.left=r[0]+'px';B.style.top=r[1]+'px';B.style.width=r[2]+'px';B.style.height=r[3]+'px'; B.style.borderRadius=(an?26:14)+'px';
 op($('bF'),an?0:1); op($('bE'),an?(1-e(t,15.5,.25)):0); op($('bK'),an?e(t,15.6,.35):0);
 const bl=e(t,16.15,.4); $('bel').style.opacity=bl; $('bel').style.transform=`scale(${{.7+.3*bl+.07*Math.sin(Math.PI*cl((t-16.3)/.35))}})`; $('bel').style.transformOrigin='left center';
 [[0,0],[1,0],[0,1],[1,1]].forEach((h,i)=>{{const x=document.querySelectorAll('.hoek')[i];op(x,o);x.style.left=(r[0]+h[0]*r[2])+'px';x.style.top=(r[1]+h[1]*r[3])+'px'}});
 // muis
 const m=K(t,[[1.9,[70,1560]],[2.1,[100,1480]],[2.95,[980,1460]],[3.6,[1000,1540]],[6.3,[640,1420]],[7.05,[260,1050]],[7.6,[330,1080]],[8.2,[250,1050]],[9.0,[700,1500]],[9.6,[930,790]],[11.1,[900,860]],[11.65,[800,1260]],[12.5,[985,1440]],[13.4,[840,1330]],[14.05,[330,1255]],[14.6,[500,1500]]]);
 if(t>2.1&&t<2.95){{m[0]=r[0]+r[2];m[1]=r[1]+r[3];}} $('muis').style.transform=`translate(${{m[0]-14}}px,${{m[1]-10}}px)`; op($('muis'),e(t,1.95,.2)*(1-e(t,14.4,.3)));
 // samen
 const c=io(cl((t-19.45)/.5));
 document.querySelectorAll('.mini').forEach((x,i)=>{{const p=e(t,17.3+i*.1,.45);op(x,p*(1-cl((c-.7)/.3)));const lb=e(t,17.95+[0,.32,.94,.62][i],.25)*(1-e(t,19.4,.15));x.style.outline=`${{7*lb}}px solid #2F6FE4`;const dx=540-(x.offsetLeft+230),dy=940-(x.offsetTop+200);x.style.transform=`translate(${{dx*c}}px,${{dy*c+(1-p)*80}}px) scale(${{1-.94*c}},${{1-.7*c}})`}});
 const P=$('loop'),len=P.getTotalLength(); P.style.strokeDasharray=len; P.style.strokeDashoffset=len*(1-io(cl((t-17.95)/1.2))); op($('pad'),t>17.95&&t<19.45?1:0);
 // losse blauwe cursor: na het wissen en bij het slot
 const cu=$('cur'); let co=0,q=[0,0,0,0]; if(t>=1.45&&t<2.1){{co=1;q=[70,1420,12,130]}} if(c>.6&&t<20.15){{co=1;const g=io(cl((t-19.85)/.3));q=[533,870,14,118+(1-g)*60]}} op(cu,co);cu.style.left=q[0]+'px';cu.style.top=q[1]+'px';cu.style.width=q[2]+'px';cu.style.height=q[3]+'px';
 // slot
 op($('eind'),t>=20.15?1:0); $('eT').textContent=typ('riddersoft.nl',t,20.15,16); op($('eC'),(t<21.1||Math.floor(t*2)%2==0)?1:0);
 [['eK',20.35],['eL',20.6],['eP',20.85]].forEach(([i,a])=>{{const p=e(t,a,.45);$(i).style.opacity=p;$(i).style.transform=`translateY(${{(1-p)*30}}px)`}});
}};render(0);
</script></body></html>"""
open(UIT, "w").write(HTML)
