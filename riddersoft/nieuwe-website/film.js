// node film.js <reel.html> <uitmap> stills t1 t2 ...   |   node film.js <reel.html> <uitmap> film <seconden>
const {chromium}=require('playwright');const [,,html,uit,wat,...r]=process.argv;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const fps=30;
const T=wat==='stills'?r.map(Number):[...Array(Math.round(r[0]*fps)).keys()].map(i=>i/fps);const W=wat==='stills'?1:4;
await Promise.all([...Array(W).keys()].map(async k=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('FOUT',e.message));
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);
for(let i=k;i<T.length;i+=W){await p.evaluate(t=>window.render(t),T[i]);await p.screenshot({path:`${uit}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:wat==='stills'?80:93})}}));
await b.close()})();
