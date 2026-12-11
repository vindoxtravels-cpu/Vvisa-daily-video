const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>console.log('LOG',m.text()));
await p.goto('file://'+__dirname+'/index.html');await p.waitForFunction('window.readyP');await p.evaluate('window.readyP');await p.waitForTimeout(300);
for(const s of process.argv[2].split(',')){await p.evaluate(t=>seek(t),+s);await p.screenshot({path:`stills2/s_${s}.png`})}
console.log('DUR',await p.evaluate('DUR'),await p.evaluate('JSON.stringify(SC.map(s=>+s.t0.toFixed(2)))'));await b.close()})();
