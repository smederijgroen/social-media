// Omslag voor reels en films (wens Laurens, 24 december 2026): geen zwart of blauw beginbeeld meer,
// maar een vaste opgemaakte omslag per merk, zodat het raster op Instagram, Facebook en LinkedIn één geheel wordt.
// Instagram, Facebook en LinkedIn nemen het eerste beeld als omslag, dus de omslag wordt 0,5 s voor de film gezet
// (geluid schuift mee, zodat beeldwissels op de beat blijven).
//
// Job: jobs/<id>.json met type "omslag":
//   brand: dvs | smederij | vistamont | riddersoft
//   video: pad in de repo naar de film (output/....mp4)
//   line: korte regel (DVS/Smederij/Vistamont) of kop (RidderSoft)
//   sub: (alleen riddersoft, optioneel) regel onder de kop
//   image: (optioneel) URL of repo-pad van een foto; anders een beeld uit de film:
//   frame: seconde in de film voor het beeld (standaard 2)
//   crop: [x,y,w,h] uitsnede van dat filmbeeld (standaard: het beeldvlak van tools/reel.js, 0,240,1080,1090)
//   position: CSS background-position van het beeld (standaard center)
//   style: "licht" voor een beeld uit een 3D-film (label IN 3D); kicker: eigen label boven het beeld (standaard ONS WERK)
//   out: (optioneel) andere naam voor de uitvoer; size: [w,h] van de omslag; alleenBeeld: true = alleen de omslag maken
//   (bijvoorbeeld om in de Instagram-app als omslag van een al geplaatste reel te kiezen)
// Uit: output/<film>-omslag.jpg en output/<film>-met-omslag.mp4 (overgeslagen als die al bestaat).
//
// Het raster op Instagram toont het midden van een 9:16-omslag als 3:4 (1080x1440). Logo en tekst blijven daarbinnen.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
let FF='ffmpeg';try{FF=require('ffmpeg-static')||FF}catch(e){}
const ff=a=>execFileSync(FF,['-v','error','-y',...a],{stdio:['ignore','ignore','inherit']});
function size(v){try{execFileSync(FF,['-i',v],{stdio:'pipe'})}catch(e){const m=String(e.stderr).match(/, (\d{3,4})x(\d{3,4})[, ]/);if(m)return [+m[1],+m[2]]}return [1080,1920]}
const hasAudio=v=>{try{execFileSync(FF,['-i',v],{stdio:'pipe'})}catch(e){return /Audio:/.test(String(e.stderr))}return false};
const esc=s=>String(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const b64=(f,t)=>`data:${t};base64,`+fs.readFileSync(f).toString('base64');
const logos={dvs:'dvs',smederij:'smederij',vistamont:'vistamont',noel:'noel'};
// Merkkleuren voor de omslag: achtergrond en accent.
const KLEUR={dvs:{bg:'#2A211C',acc:'#B8860B',site:'deurenvanstaal.com',logo:130},
 smederij:{bg:'#7A3B22',acc:'#E8B27A',site:'smederijpapendrecht.nl',logo:120},
 vistamont:{bg:'#14323A',acc:'#C9A45C',site:'vistamont.nl',logo:120},
 // Noël & Co (kraamcadeaus): themakleur van noelenco.nl. Zolang logos/noel-logo-transparant-donker.png ontbreekt, staat de naam als tekst.
 noel:{bg:'#F7EEE8',acc:'#E88D7A',ink:'#3A2A25',site:'noelenco.nl',logo:120,naam:'Noël & Co',logoFile:'logos/noel-logo-transparant-donker.png'}};
function brandFonts(){if(!FONTS)return '<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500&family=Inter:wght@400;500&display=swap" rel=stylesheet>';
 const f=(n,w,p,fl)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(${b64(`${FONTS}/node_modules/@fontsource/${p}/files/${fl}`,'font/woff2')})}`;
 return '<style>'+f('Playfair Display',500,'playfair-display','playfair-display-latin-500-normal.woff2')+f('Inter',400,'inter','inter-latin-400-normal.woff2')+f('Inter',500,'inter','inter-latin-500-normal.woff2')+'</style>'}
const FONTS=process.env.FONTS_DIR; // map met node_modules/@fontsource (voor RidderSoft-letters zonder internet)
function rsFonts(){if(!FONTS)return '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600&family=Schibsted+Grotesk:wght@400;500&family=IBM+Plex+Sans&display=swap" rel=stylesheet>';
 const f=(n,w,p,fl)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(${b64(`${FONTS}/node_modules/@fontsource/${p}/files/${fl}`,'font/woff2')})}`;
 return '<style>'+f('Bricolage Grotesque',600,'bricolage-grotesque','bricolage-grotesque-latin-600-normal.woff2')+f('Schibsted Grotesk',400,'schibsted-grotesk','schibsted-grotesk-latin-400-normal.woff2')+f('Schibsted Grotesk',500,'schibsted-grotesk','schibsted-grotesk-latin-500-normal.woff2')+f('IBM Plex Sans',400,'ibm-plex-sans','ibm-plex-sans-latin-400-normal.woff2')+'</style>'}
function html(j,img,w,h){const safe=Math.min(h,Math.round(w*4/3)),top=Math.round((h-safe)/2);
 if(j.brand==='riddersoft'){const logo=fs.readFileSync('logos/riddersoft-logo.svg','utf8');
  return `<!doctype html><meta charset=utf-8>${rsFonts()}<style>*{margin:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;background:#F1F4F7;font-family:'Schibsted Grotesk',sans-serif;color:#16181C;position:relative;overflow:hidden}
.z{position:absolute;left:84px;right:84px;top:${top+70}px;height:${safe-140}px;display:flex;flex-direction:column}
.merk{display:flex;align-items:center;gap:18px}.merk svg{width:64px;height:64px}.wm{font-family:'IBM Plex Sans';font-size:26px;letter-spacing:.32em}.wm span{color:#4E5D6E}
h1{font-family:'Bricolage Grotesque';font-weight:600;font-size:${j.line.length>34?84:96}px;line-height:1.04;letter-spacing:-.02em;margin-top:56px}
.cur{display:inline-block;width:12px;height:.8em;background:#2F6FE4;margin-left:12px;vertical-align:-.05em}
.sub{font-size:36px;line-height:1.3;color:#4E5D6E;margin-top:24px}
.kaart{flex:1;margin-top:48px;border-radius:28px;overflow:hidden;background:#0E1626 url("${img}") ${j.position||'center'}/cover no-repeat;box-shadow:0 30px 60px -30px rgba(22,24,28,.45)}
.voet{display:flex;align-items:center;gap:24px;margin-top:40px;font-size:28px;color:#4E5D6E}.lijn{flex:1;height:3px;background:#2F6FE4;position:relative}.lijn:after{content:'';position:absolute;right:-6px;top:-5px;width:13px;height:13px;border-radius:50%;background:#2F6FE4}
</style><div class=z><div class=merk>${logo}<span class=wm>RIDDER<span>SOFT</span></span></div><h1>${esc(j.line)}<span class=cur></span></h1>${j.sub?`<div class=sub>${esc(j.sub)}</div>`:''}<div class=kaart></div><div class=voet><div class=lijn></div><span>riddersoft.nl</span></div></div>`}
 // Merkomslag (wens Laurens 24 dec: niet saai, wel gestructureerd, herkenbaar en met kleur):
 // vaste opbouw per merk in de eigen merkkleur: wit logo, klein label, groot beeld, grote titel, webadres.
 const k=KLEUR[j.brand],lf=k.logoFile||`logos/${logos[j.brand]}-logo-transparant-wit.png`,ink=k.ink||'#fff';
 const logo=fs.existsSync(lf)?`<img src="${b64(lf,'image/png')}">`:`<span class=wm>${esc(k.naam||j.brand)}</span>`;
 return `<!doctype html><meta charset=utf-8>${brandFonts()}<style>*{margin:0;box-sizing:border-box}
body{width:${w}px;height:${h}px;background:${k.bg};position:relative;overflow:hidden;font-family:Inter,sans-serif;color:${ink}}
body:before{content:'';position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 0%,rgba(255,255,255,.10),rgba(255,255,255,0) 60%)}
.z{position:absolute;left:64px;right:64px;top:${top+56}px;height:${safe-112}px;display:flex;flex-direction:column}
.logo{text-align:center;height:${k.logo}px}.logo img{height:${k.logo}px}.wm{font-family:'Playfair Display',Georgia,serif;font-size:76px;line-height:${k.logo}px;color:${ink}}
.lab{margin-top:40px;display:flex;align-items:center;gap:18px;font-size:26px;letter-spacing:.28em;font-weight:500;color:${k.acc}}.lab:after{content:'';flex:1;height:2px;background:${k.acc};opacity:.7}
.m{flex:1;margin-top:22px;background:#000 url("${img}") ${j.position||'center'}/cover no-repeat;outline:2px solid ${k.acc};outline-offset:10px}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:${j.line.length>26?70:80}px;line-height:1.08;margin-top:46px}
.voet{display:flex;align-items:center;gap:18px;margin-top:26px;font-size:28px;letter-spacing:.06em;opacity:.85}.voet i{width:56px;height:2px;background:${k.acc}}
</style><div class=z><div class=logo>${logo}</div><div class=lab>${esc(j.kicker||(j.style==='licht'?'IN 3D':'ONS WERK'))}</div><div class=m></div><h1>${esc(j.line)}</h1><div class=voet><i></i>${k.site}</div></div>`}
(async()=>{const b=await chromium.launch();const done=[];fs.mkdirSync('.omslag-tmp',{recursive:true});
for(const f of fs.readdirSync('jobs').filter(x=>x.endsWith('.json'))){const j=JSON.parse(fs.readFileSync('jobs/'+f));if(j.type!=='omslag')continue;
 const base=j.out||path.basename(j.video,'.mp4'),jpg=`output/${base}-omslag.jpg`,mp4=`output/${base}-met-omslag.mp4`;if(fs.existsSync(j.alleenBeeld?jpg:mp4))continue;
 if(!fs.existsSync(j.video)){console.error('film ontbreekt',j.video);continue}
 const [w,h]=j.size||size(j.video);let img=j.image;
 if(img&&!/^https?:/.test(img))img=b64(img,'image/jpeg');
 if(!img){const c=j.crop||(h===1920&&j.brand!=='riddersoft'?[0,240,1080,1090]:null),png=`.omslag-tmp/${base}.png`;
  ff(['-ss',String(j.frame??2),'-i',j.video,'-frames:v','1',...(c?['-vf',`crop=${c[2]}:${c[3]}:${c[0]}:${c[1]}`]:[]),png]);img=b64(png,'image/png')}
 const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(html(j,img,w,h),{waitUntil:'networkidle'});await p.waitForTimeout(800);
 await p.screenshot({path:jpg,type:'jpeg',quality:93});await p.close();
 if(j.alleenBeeld){done.push(base);continue}
 const a=hasAudio(j.video);
 ff(['-loop','1','-t','0.5','-i',jpg,'-i',j.video,'-filter_complex',
  `[0:v]scale=${w}:${h},setsar=1,fps=30,format=yuv420p[c];[1:v]scale=${w}:${h},setsar=1,fps=30,format=yuv420p[v];[c][v]concat=n=2:v=1:a=0[ov]`+(a?';[1:a]adelay=500|500,aresample=48000[oa]':''),
  '-map','[ov]',...(a?['-map','[oa]','-c:a','aac','-b:a','128k','-ac','2']:[]),'-c:v','libx264','-preset','veryfast','-crf','20','-maxrate','4500k','-bufsize','9000k','-g','60','-movflags','+faststart',mp4]);
 done.push(base)}
fs.rmSync('.omslag-tmp',{recursive:true,force:true});console.log('omslagen klaar',done);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
