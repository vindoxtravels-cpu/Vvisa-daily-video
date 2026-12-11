const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');const path=require('path');
const [,,dir,mode,a,b]=process.argv;
(async()=>{const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});
const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()=='error')console.log('CONERR',m.text())});
await p.goto('file://'+path.resolve(dir)+'/index.html');await p.evaluate('window.readyP');await p.waitForTimeout(400);
if(mode=='sfx'){fs.writeFileSync(path.resolve(dir)+'/sfx.json',JSON.stringify(await p.evaluate('SFXLOG')));await br.close();return}
if(mode=='still'){fs.mkdirSync(dir+'/stills',{recursive:true});for(const s of a.split(',')){await p.evaluate(t=>seek(t),+s);await p.screenshot({path:`${dir}/stills/${s}.png`})}await br.close();return}
// render frames [a,b)
const out=`${dir}/part_${a}.mp4`;const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-r','30',out]);
for(let n=+a;n<+b;n++){await p.evaluate(t=>seek(t),n/30);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));console.log('done',out);await br.close()})();
