const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/index.html');await p.waitForFunction('window.readyP');
const r=await p.evaluate(()=>({dur:DUR,anchor:3.0,sections:SECT,sfx:EVT.sort((a,b)=>a[0]-b[0]),music_fx:MFX,av:AVUSED.length}));
require('fs').writeFileSync('day22_timeline.json',JSON.stringify(r));console.log(r.dur,r.sfx.length,r.av);await b.close()})();
