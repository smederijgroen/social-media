// node post.js <post.html> <uitvoer-voorvoegsel>
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);let i=0;for(const s of await p.$$('section'))await s.screenshot({path:`${process.argv[3]}-0${++i}.jpg`,type:'jpeg',quality:93});await b.close()})();
