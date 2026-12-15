// Maakt per job in jobs/*.json de opgemaakte post (1080x1350) en het verhaal (1080x1920).
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const logos={dvs:'dvs',smederij:'smederij',vistamont:'vistamont'};
const b64=f=>'data:image/png;base64,'+fs.readFileSync(f).toString('base64');
const esc=s=>String(s||'').replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
// Foto vult altijd het hele beeld (geen witte balken boven/onder; wens Laurens dec 2026).
// Logo (wit) bovenaan en de regel onderaan liggen op een zachte donkere verloop over de foto.
// Optioneel per job: position / size (post) en storyPosition / storySize / storyImage (verhaal).
function html(j,w,h){const logo=b64(`logos/${logos[j.brand]}-logo-transparant-wit.png`);const story=h>1400;
const pos=(story&&j.storyPosition)||j.position||'center',size=(story&&j.storySize)||(!story&&j.size)||'cover';
return `<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&display=swap" rel=stylesheet><style>
*{margin:0;box-sizing:border-box}body{width:${w}px;height:${h}px;background:#111 url("${(story&&j.storyImage)||j.image}") ${pos}/${size} no-repeat;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:#fff}
.gt{position:absolute;left:0;right:0;top:0;height:${story?520:380}px;background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0))}
.gb{position:absolute;left:0;right:0;bottom:0;height:${story?620:420}px;background:linear-gradient(rgba(0,0,0,0),rgba(0,0,0,.65))}
.logo{position:absolute;top:${story?150:44}px;left:0;right:0;text-align:center}.logo img{height:${story?150:128}px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.35))}
.b{position:absolute;left:0;right:0;bottom:${story?300:74}px;text-align:center}.l{width:64px;height:2px;background:#b08d57;margin:0 auto 26px}
.t{font-size:${story?30:28}px;letter-spacing:.3em;font-weight:500;padding-left:.3em;text-shadow:0 2px 10px rgba(0,0,0,.45)}</style><div class=gt></div><div class=gb></div><div class=logo><img src="${logo}"></div><div class=b><div class=l></div><div class=t>${esc(j.line).toUpperCase()}</div></div>`}
(async()=>{const b=await chromium.launch();const done=[];
for(const f of fs.readdirSync('jobs').filter(x=>x.endsWith('.json'))){const j=JSON.parse(fs.readFileSync('jobs/'+f));
 if(j.type==='crop'){ // losse foto's 4:5 bijsnijden als JPEG (Instagram-carrousel)
  for(const [i,it] of (j.images||[]).entries()){const u=typeof it==='string'?it:it.url,fit=(typeof it==='object'&&it.fit)||j.fit||'cover';const out=`output/${j.id}-${i+1}.jpg`;if(fs.existsSync(out))continue;
   const p=await b.newPage({viewport:{width:1080,height:1350}});
   await p.setContent(`<style>*{margin:0}body{width:1080px;height:1350px;background:#f7f5f1 url("${u}") center/${fit} no-repeat}</style>`,{waitUntil:'networkidle'});
   await p.waitForTimeout(800);await p.screenshot({path:out,type:'jpeg',quality:92});await p.close();done.push(out)}
  continue}
 if(j.type!=='photo'||fs.existsSync(`output/${j.id}-post.jpg`))continue;
 for(const [n,w,h] of [['post',1080,1350],['verhaal',1080,1920]]){const p=await b.newPage({viewport:{width:w,height:h}});
  await p.setContent(html(j,w,h),{waitUntil:'networkidle'});await p.waitForTimeout(800);
  await p.screenshot({path:`output/${j.id}-${n}.jpg`,type:'jpeg',quality:92});await p.close();done.push(`${j.id}-${n}`)}}
console.log('klaar',done);await b.close()})().catch(e=>{console.error(e);process.exit(1)});
