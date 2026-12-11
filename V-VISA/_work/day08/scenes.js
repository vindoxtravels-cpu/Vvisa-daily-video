const CP='#C8742C';
const GLOBE='<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="56" fill="none" stroke="#EBB54A" stroke-width="6"/><ellipse cx="75" cy="75" rx="24" ry="56" fill="none" stroke="#EBB54A" stroke-width="5"/><line x1="19" y1="75" x2="131" y2="75" stroke="#EBB54A" stroke-width="5"/><path d="M28 48 Q75 62 122 48M28 102 Q75 88 122 102" fill="none" stroke="#EBB54A" stroke-width="4"/></svg>';
const LINES=(p,x,y,n,w0,col)=>{for(let i=0;i<n;i++)D(p,`left:${x}px;top:${y+i*46}px;width:${w0-(i%2)*70}px;height:16px;border-radius:8px;background:${col||'#E3D8BF'}`)};

/* ===== 1 Hook: admission letter + passport + ? ===== */
scene(1,root=>{const d={};
 d.letter=D(root,'left:80px;top:650px;width:520px;height:660px;transform-origin:50% 50%','','card ltc');
 D(d.letter,'left:36px;top:30px','ADMISSION LETTER','lab');
 D(d.letter,`left:36px;top:78px;font-size:46px;font-weight:800;color:${INK}`,'Congratulations!');
 LINES(d.letter,36,170,6,440);
 d.seal=D(d.letter,'left:340px;top:480px;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#F5CE7A,#B5651D);box-shadow:0 8px 18px rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center;font-size:64px;color:#fff;font-weight:800','★');
 d.pass=D(root,'left:610px;top:760px;width:380px;height:520px;border-radius:26px;background:linear-gradient(160deg,#1D4A33,#0C2417);border:4px solid #EBB54A;box-shadow:0 26px 56px rgba(0,0,0,.45)');
 D(d.pass,'left:0;top:56px;width:380px;text-align:center;font-weight:800;font-size:32px;letter-spacing:7px;color:#EBB54A','PASSPORT');
 D(d.pass,'left:115px;top:150px;width:150px;height:150px','',null).innerHTML=GLOBE;
 D(d.pass,'left:0;top:360px;width:380px;text-align:center;font-weight:700;font-size:26px;letter-spacing:5px;color:#EBB54A;opacity:.8','NO VISA YET');
 d.q=D(root,`left:650px;top:560px;width:300px;height:300px;border-radius:50%;background:${CORAL};color:#fff;display:flex;align-items:center;justify-content:center;font-size:210px;font-weight:800;box-shadow:0 20px 50px rgba(217,84,43,.45);opacity:0`,'?');
 d.stamp=D(root,`left:110px;top:900px;padding:14px 34px;border:8px solid ${CORAL};color:${CORAL};font-weight:800;font-size:64px;letter-spacing:5px;border-radius:18px;opacity:0;background:rgba(246,238,223,.92)`,'NOT A VISA');
 d.chip=mkChip(root,'admission ≠ visa','left:330px;top:1330px;opacity:0',GOLD,INK,36);
 return d},(c,t)=>{const T=t-CS[0];
 c.letter.style.opacity=clamp(pr(T,0,.2));c.letter.style.transform=`translateY(${(1-eb(pr(T,0,.5)))*60}px) rotate(-4deg)`;
 const pp=eb(pr(T,.5,.5));c.pass.style.opacity=clamp(pr(T,.5,.15));c.pass.style.transform=`translateX(${(1-pp)*320}px) rotate(5deg)`;
 const sl=eb(pr(T,1.0,.4));c.seal.style.transform=`scale(${sl})`;
 const q=eb(pr(T,1.6,.5));c.q.style.opacity=clamp(pr(T,1.6,.15));c.q.style.transform=`scale(${.3+.7*q}) rotate(${(1-q)*-30}deg)`;
 const s=pr(T,2.5,.18);c.stamp.style.opacity=s>0?1:0;c.stamp.style.transform=`rotate(-8deg) scale(${s>=1?1:2.6-1.6*eo(s)}) translate(${s>=1&&T<2.8?(Math.sin(T*90)*4):0}px,0)`;
 pop(c.chip,T,3.2,.4)});

/* ===== 2 Ground: separate step + official website ===== */
scene(2,root=>{const d={};
 d.a=D(root,'left:70px;top:600px;width:400px;height:250px','','card ltc');
 D(d.a,'left:30px;top:24px','ONE','lab');D(d.a,`left:30px;top:66px;font-size:48px;font-weight:800;color:${INK}`,'Admission');
 D(d.a,`left:30px;top:150px;width:70px;height:70px;border-radius:50%;background:${MINT};color:${INK};font-size:44px;font-weight:800;display:flex;align-items:center;justify-content:center`,'✓');
 d.b=D(root,'left:610px;top:600px;width:400px;height:250px','','card ltc');
 D(d.b,'left:30px;top:24px','ANOTHER','lab');D(d.b,`left:30px;top:66px;font-size:48px;font-weight:800;color:${INK}`,'Visa');
 D(d.b,`left:30px;top:150px;width:70px;height:70px;border-radius:50%;background:#E8DEC8;color:${INK};font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center`,'?');
 d.link=D(root,`left:480px;top:722px;width:120px;height:0;border-top:8px dotted ${AMB};transform-origin:0 50%`);
 d.sep=mkChip(root,'separate step','left:370px;top:868px;opacity:0',INK,'#fff',32);
 d.win=D(root,'left:70px;top:960px;width:940px;height:430px;overflow:hidden','','card ltc');
 D(d.win,'left:0;top:0;width:940px;height:80px;background:#EADFC6;border-bottom:2px solid rgba(16,40,29,.08)');
 [0,1,2].forEach(i=>D(d.win,`left:${30+i*34}px;top:29px;width:22px;height:22px;border-radius:50%;background:${['#D9542B','#EBB54A','#8FD1A8'][i]}`));
 d.url=D(d.win,'left:150px;top:13px;width:740px;height:54px;border-radius:27px;background:#fff;font-family:DejaVu Sans Mono,monospace;font-size:26px;line-height:54px;padding:0 26px;color:'+INK,'');
 d.rows=[];['Documents','Funds','Appointment'].forEach((n,i)=>{const r=D(d.win,`left:46px;top:${110+i*98}px;width:700px;height:80px`);
  const tk=D(r,'left:0;top:6px;width:68px;height:68px;border-radius:50%;background:#E8DEC8;display:flex;align-items:center;justify-content:center;font-size:42px;font-weight:800;color:transparent','✓');
  D(r,`left:96px;top:10px;font-size:44px;font-weight:700;color:${INK}`,n);d.rows.push({r,tk})});
 d.mag=D(root,'left:0;top:0;width:150px;height:150px;opacity:0','<svg width="150" height="150" viewBox="0 0 150 150"><circle cx="60" cy="60" r="44" fill="rgba(235,181,74,.2)" stroke="#10281D" stroke-width="10"/><line x1="92" y1="92" x2="138" y2="138" stroke="#10281D" stroke-width="16" stroke-linecap="round"/></svg>');
 d.foot=D(root,'','Illustrative example','foot');d.foot.style.color=INK;
 return d},(c,t)=>{const T=t-CS[2];
 [c.a,c.b].forEach((e,i)=>{const p=eo(pr(T,.1,.5));e.style.opacity=clamp(pr(T,.1,.2));e.style.transform=`translateX(${(1-p)*(i?400:-400)}px)`});
 c.link.style.transform=`scaleX(${eo(pr(T,.6,.4))})`;pop(c.sep,T,1.0,.4);
 const w=pr(T,1.7,.5);c.win.style.opacity=clamp(pr(T,1.7,.2));c.win.style.transform=`translateY(${(1-eb(w))*80}px)`;
 const txt='official-german-website';c.url.textContent=txt.slice(0,Math.floor(pr(T,2.0,1.2)*txt.length))+(Math.floor(T*2)%2?'|':'');
 c.rows.forEach((o,i)=>{const on=T>=3.5+i*.6;tick(o.tk,on,true);const p=eb(pr(T,3.5+i*.6,.3));o.tk.style.transform=on?`scale(${.6+.4*p})`:'scale(1)'});
 const my=3.5+Math.min(2,Math.floor(Math.max(0,T-3.5)/.6))*98;
 c.mag.style.opacity=clamp(pr(T,2.6,.2));c.mag.style.left=(690+Math.sin(t*2.2)*14)+'px';c.mag.style.top=(960+60+Math.max(0,Math.min(2,(T-3.3)/.6))*98+Math.cos(t*2.6)*8)+'px';c.mag.style.transform=`rotate(${Math.sin(t*2)*6}deg)`});

/* ===== 3 Problem: late timeline, mismatched docs, delay ===== */
scene(3,root=>{const d={};
 d.tl=D(root,'left:70px;top:620px;width:940px;height:420px','','card dkc');
 D(d.tl,'left:40px;top:26px','YOUR TIMELINE','lab').style.color='#BFE3C9';
 d.cells=[];for(let i=0;i<10;i++)d.cells.push(D(d.tl,`left:${40+i*86}px;top:130px;width:74px;height:120px;border-radius:16px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.16)`));
 d.star=D(d.tl,`left:${40+10}px;top:140px;font-size:54px;color:${INK};font-weight:800;opacity:0`,'★');
 d.m1=mkChip(d.tl,'admission!','left:30px;top:290px;opacity:0',GOLD,INK,30);
 d.m2=mkChip(d.tl,'visa starts late','left:500px;top:290px;opacity:0',CORAL,'#fff',30);
 d.sweep=D(d.tl,`left:40px;top:118px;width:74px;height:144px;border-radius:18px;border:5px solid ${GOLD};opacity:0`);
 d.sa=D(root,'left:60px;top:620px;width:450px;height:360px','','card ltc');d.sb=D(root,'left:570px;top:620px;width:450px;height:360px','','card ltc');
 [[d.sa,'DOCUMENT A','A. KUMAR'],[d.sb,'DOCUMENT B','AJAY K.']].forEach(([c,l,n])=>{D(c,'left:30px;top:24px;color:'+INK,l,'lab');D(c,'left:30px;top:70px;font-size:46px;font-weight:800;color:'+INK,n);[0,1,2].forEach(i=>D(c,`left:30px;top:${160+i*50}px;width:${360-i*60}px;height:18px;border-radius:9px;background:#E3D8BF`))});
 d.ul=D(root,'left:90px;top:682px;width:300px;height:7px;border-radius:4px;background:'+CORAL+';transform-origin:0 50%;opacity:0');d.ul2=D(root,'left:600px;top:682px;width:300px;height:7px;border-radius:4px;background:'+CORAL+';transform-origin:0 50%;opacity:0');
 d.ne=D(root,`left:456px;top:730px;width:168px;height:168px;border-radius:50%;background:${CORAL};color:#fff;font-size:110px;font-weight:800;display:flex;align-items:center;justify-content:center;opacity:0;z-index:5;box-shadow:0 14px 34px rgba(217,84,43,.5)`,'≠');
 d.stamp=D(root,`left:250px;top:1090px;padding:14px 40px;border:8px solid ${CORAL};color:${CORAL};font-weight:800;font-size:76px;letter-spacing:6px;border-radius:18px;opacity:0;background:rgba(15,42,31,.9)`,'DELAYED');
 d.chip=mkChip(root,'both slow it down','left:330px;top:1250px;opacity:0',GOLD,INK,34);
 d.foot=D(root,'','Illustrative example','foot');d.foot.style.color='#fff';
 return d},(c,t)=>{const a0=CS[4],T=t-a0;
 const tlo=clamp(pr(t,a0+.2,.2))*(1-clamp(pr(t,CS[5],.25)));c.tl.style.opacity=tlo;c.tl.style.transform=`translateY(${(1-eb(pr(t,a0+.2,.5)))*60}px)`;
 c.cells.forEach((e,i)=>{const gold=i===0&&T>.6,bad=i===7&&T>3.3;e.style.background=gold?GOLD:bad?CORAL:(i>0&&i<7&&T>1.2+i*.28?'rgba(143,209,168,.25)':'rgba(255,255,255,.1)')});
 c.star.style.opacity=pr(T,.6,.2);c.star.style.transform=`scale(${eb(pr(T,.6,.4))})`;
 pop(c.m1,T,.7,.35);pop(c.m2,T,3.4,.35);
 const sw=pr(T,1.2,2.0);c.sweep.style.opacity=(sw>0&&sw<1)?1:0;c.sweep.style.left=(40+eio(sw)*7*86-3)+'px';
 const b0=CS[5];[c.sa,c.sb].forEach((e,i)=>{const p=eo(pr(t,b0,.5));e.style.opacity=clamp(pr(t,b0,.2))*(1-clamp(pr(t,CS[6]+1.4,.3))*.6);e.style.transform=`translateX(${(1-p)*(i?500:-500)}px)`});
 c.ul.style.opacity=t>b0+.9?1:0;c.ul2.style.opacity=t>b0+1.0?1:0;c.ul.style.transform=`scaleX(${eo(pr(t,b0+.9,.35))})`;c.ul2.style.transform=`scaleX(${eo(pr(t,b0+1.0,.35))})`;
 const n=pr(t,b0+1.3,.2);c.ne.style.opacity=n>0?1:0;c.ne.style.transform=`scale(${n>=1?1:2.4-1.4*eo(n)}) rotate(${n>=1?-6:0}deg)`;
 const s=pr(t,CS[6]+.15,.18);c.stamp.style.opacity=s>0?1:0;c.stamp.style.transform=`rotate(-6deg) scale(${s>=1?1:2.6-1.6*eo(s)})`;
 pop(c.chip,t,CS[6]+.9,.4)});

/* ===== 4 Number: dial on 3 ===== */
scene(4,root=>{const d={};
 d.dial=D(root,'left:230px;top:620px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#E3D8BF);box-shadow:0 30px 60px rgba(16,40,29,.3),0 0 0 14px #fff,0 0 0 20px #C8B58A');
 d.ticks=D(d.dial,'left:0;top:0;width:620px;height:620px');
 for(let i=0;i<24;i++)D(d.ticks,`left:306px;top:12px;width:8px;height:${i%6?28:50}px;background:${INK};transform-origin:4px 298px;transform:rotate(${i*15}deg);border-radius:4px`);
 d.ctr=D(d.dial,`left:150px;top:150px;width:320px;height:320px;border-radius:50%;background:${INK};display:flex;align-items:center;justify-content:center;font-size:210px;font-weight:800;color:${GOLD}`,'3');
 d.nd=D(d.dial,'left:296px;top:-26px;width:28px;height:80px;background:'+CORAL+';clip-path:polygon(50% 100%,0 0,100% 0);z-index:4');
 d.ring=D(root,'left:230px;top:620px;width:620px;height:620px;border-radius:50%;border:10px solid '+GOLD+';opacity:0');
 d.chip=mkChip(root,'3 steps','left:410px;top:1290px;opacity:0',INK,GOLD,44);
 return d},(c,t)=>{const T=t-CS[7];
 c.dial.style.opacity=clamp(pr(T,0,.2));c.dial.style.transform=`scale(${.6+.4*eb(pr(T,0,.5))})`;
 const r=eo(pr(T,.1,1.0));c.ticks.style.transform=`rotate(${(1-r)*-540}deg)`;
 const cnt=Math.min(3,Math.floor(pr(T,.2,.9)*3)+1);c.ctr.textContent=cnt;c.ctr.style.transform=`scale(${1+(cnt===3?.12*Math.sin(pr(T,1.1,.4)*Math.PI):0)})`;
 const rp=pr(T,1.1,.7);c.ring.style.opacity=rp>0&&rp<1?1-rp:0;c.ring.style.transform=`scale(${1+rp*.35})`;
 pop(c.chip,T,1.2,.4)});

/* ===== 5 Step 1: admission + course language ===== */
scene(5,root=>{const d={};d.sb=stepBar(root,0);
 d.card=D(root,'left:70px;top:690px;width:940px;height:690px','','card dkc');
 D(d.card,'left:46px;top:32px','1 · ADMISSION','lab').style.color='#BFE3C9';
 D(d.card,'left:46px;top:76px;font-size:70px;font-weight:800;color:#fff','Your admission');
 d.row=D(d.card,'left:46px;top:220px;width:848px;height:140px;border-radius:26px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.15)');
 d.tk=D(d.row,'left:30px;top:38px;width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800;color:transparent','✓');
 D(d.row,'left:124px;top:34px;font-size:44px;font-weight:700;color:#fff','University letter ready');
 D(d.card,'left:46px;top:392px','COURSE TAUGHT IN','lab').style.color='#BFE3C9';
 d.en=D(d.card,'left:46px;top:436px;width:408px;height:130px;border-radius:26px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.15);display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:800;color:#fff','English');
 d.de=D(d.card,'left:486px;top:436px;width:408px;height:130px;border-radius:26px;background:rgba(255,255,255,.08);border:3px solid rgba(255,255,255,.15);display:flex;align-items:center;justify-content:center;font-size:52px;font-weight:800;color:#fff','German');
 d.chip=mkChip(d.card,'language proof depends on it','left:46px;top:596px;opacity:0',GOLD,INK,32);
 d.cu=cursor(root);d.rp=ripple(root,0,0);
 return d},(c,t)=>{const a=CS[8],T=t-a;updStepBar(c.sb,0,false,t,a);
 c.card.style.opacity=clamp(pr(t,a+.2,.2));c.card.style.transform=`translateY(${(1-eb(pr(t,a+.2,.5)))*70}px)`;
 const on=T>=2.4;tick(c.tk,on,false);c.tk.style.transform=on?`scale(${.6+.4*eb(pr(T,2.4,.3))})`:'scale(1)';c.row.style.borderColor=on?MINT:'rgba(255,255,255,.15)';c.row.style.background=on?'rgba(143,209,168,.14)':'rgba(255,255,255,.08)';
 const e1=T>=4.8,e2=T>=5.5;
 [[c.en,e1,T-4.8],[c.de,e2,T-5.5]].forEach(([e,o,q])=>{e.style.borderColor=o?GOLD:'rgba(255,255,255,.15)';e.style.background=o?'rgba(235,181,74,.2)':'rgba(255,255,255,.08)';e.style.transform=o?`scale(${1+.05*Math.sin(clamp(q*3,0,1)*Math.PI)})`:'scale(1)'});
 pop(c.chip,T,6.3,.4);
 moveCursor(c.cu,t,[[a+3.9,900,700],[a+4.8,300,1180],[a+5.5,760,1180]]);c.cu.style.opacity=(T>3.9&&T<6.6)?clamp(pr(T,3.9,.2)):0;
 c.rp.style.left=(300-30)+'px';c.rp.style.top=(1180-30)+'px';updRipple(c.rp,t,a+4.8)});

/* ===== 6 Step 2: funds + blocked account ===== */
scene(6,root=>{const d={};d.sb=stepBar(root,1);
 d.card=D(root,'left:70px;top:690px;width:940px;height:690px','','card ltc');
 D(d.card,'left:46px;top:32px','2 · FUNDS','lab');
 D(d.card,'left:46px;top:76px;font-size:70px;font-weight:800;color:'+INK,'Your funds');
 D(d.card,'left:46px;top:214px','CAN YOU SUPPORT YOURSELF?','lab');
 d.rows=[];['Tuition','Living costs'].forEach((n,i)=>{const r=D(d.card,`left:46px;top:${256+i*130}px;width:400px;height:106px;border-radius:22px;background:#F6EEDF;border:3px solid #E3D8BF`);
  const tk=D(r,'left:20px;top:20px;width:62px;height:62px;border-radius:50%;background:#E8DEC8;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800;color:transparent','✓');
  D(r,`left:100px;top:26px;font-size:36px;font-weight:700;color:${INK}`,n);d.rows.push({r,tk})});
 d.bar=D(d.card,'left:46px;top:540px;width:400px;height:26px;border-radius:13px;background:#E8DEC8');d.barf=D(d.bar,`left:0;top:0;height:26px;width:0;border-radius:13px;background:linear-gradient(90deg,${MINT},${GOLD})`);
 d.pan=D(d.card,'left:486px;top:214px;width:408px;height:430px;border-radius:26px;background:#1D4A33;box-shadow:0 18px 40px rgba(16,40,29,.3);opacity:0');
 D(d.pan,'left:30px;top:24px','BLOCKED ACCOUNT','lab').style.color='#BFE3C9';
 d.sh=D(d.pan,'left:150px;top:90px;width:108px;height:130px;border:24px solid #CFE0CF;border-bottom:none;border-radius:54px 54px 0 0');
 d.body=D(d.pan,`left:104px;top:190px;width:200px;height:150px;border-radius:26px;background:${GOLD}`);
 D(d.body,`left:82px;top:42px;width:36px;height:36px;border-radius:50%;background:${INK}`);D(d.body,`left:92px;top:68px;width:16px;height:48px;border-radius:8px;background:${INK}`);
 d.cap=D(d.pan,'left:0;top:362px;width:408px;text-align:center;font-weight:700;font-size:30px;color:#fff','money set aside for you');
 d.foot=D(root,'','Illustrative example','foot');d.foot.style.color=INK;
 return d},(c,t)=>{const a=CS[10],T=t-a;updStepBar(c.sb,1,true,t,a);
 c.card.style.opacity=clamp(pr(t,a+.2,.2));c.card.style.transform=`translateY(${(1-eb(pr(t,a+.2,.5)))*70}px)`;
 c.rows.forEach((o,i)=>{const on=T>=1.6+i*.8;tick(o.tk,on,true);o.tk.style.transform=on?`scale(${.6+.4*eb(pr(T,1.6+i*.8,.3))})`:'scale(1)';o.r.style.borderColor=on?MINT:'#E3D8BF'});
 c.barf.style.width=(400*eio(pr(T,1.6,2.2)))+'px';
 const p=eb(pr(T,4.3,.5));c.pan.style.opacity=clamp(pr(T,4.3,.2));c.pan.style.transform=`translateX(${(1-p)*160}px) scale(${.85+.15*p})`;
 const lk=eb(pr(T,5.2,.4));c.sh.style.transform=`translateY(${(1-lk)*-34}px)`;c.sh.style.borderColor=lk>.9?'#8FD1A8':'#CFE0CF';c.body.style.background=lk>.9?'#EBB54A':'#D8A740'});

/* ===== 7 Official website: check current numbers ===== */
scene(7,root=>{const d={};d.sb=stepBar(root,1);
 d.win=D(root,'left:70px;top:700px;width:940px;height:680px;overflow:hidden','','card ltc');
 D(d.win,'left:0;top:0;width:940px;height:90px;background:#EADFC6;border-bottom:2px solid rgba(16,40,29,.08)');
 [0,1,2].forEach(i=>D(d.win,`left:${30+i*34}px;top:32px;width:22px;height:22px;border-radius:50%;background:${['#D9542B','#EBB54A','#8FD1A8'][i]}`));
 d.url=D(d.win,'left:150px;top:18px;width:740px;height:54px;border-radius:27px;background:#fff;font-family:DejaVu Sans Mono,monospace;font-size:26px;line-height:54px;padding:0 26px;color:'+INK,'');
 D(d.win,'left:46px;top:140px;width:520px;height:46px;border-radius:12px;background:#E3D8BF');
 d.hh=D(d.win,'left:46px;top:230px;width:700px;height:120px;border-radius:20px;background:rgba(235,181,74,.25);font-size:54px;font-weight:800;line-height:120px;padding:0 30px;color:'+INK,'Current numbers');
 d.hl=D(d.win,'left:46px;top:230px;width:0;height:120px;border-radius:20px;background:rgba(143,209,168,.5)');
 [0,1,2].forEach(i=>D(d.win,`left:46px;top:${400+i*70}px;width:${760-i*90}px;height:20px;border-radius:10px;background:#E3D8BF`));
 d.chip=mkChip(root,'check the official site','left:230px;top:1250px;opacity:0;z-index:6',INK,GOLD,36);
 d.cu=cursor(root);
 return d},(c,t)=>{const a=CS[13],T=t-a;updStepBar(c.sb,1,false,t,a);
 c.win.style.opacity=clamp(pr(t,a+.15,.2));c.win.style.transform=`translateY(${(1-eb(pr(t,a+.15,.5)))*70}px)`;
 const txt='official-german-website';c.url.textContent=txt.slice(0,Math.floor(pr(T,.3,1.0)*txt.length))+(Math.floor(T*2)%2?'|':'');
 c.hl.style.width=(700*eio(pr(T,1.5,.9)))+'px';
 moveCursor(c.cu,t,[[a+1.0,860,1150],[a+2.0,360,1060]]);
 pop(c.chip,T,2.3,.4)});

/* ===== 8 Step 3: insurance + appointment ===== */
scene(8,root=>{const d={};d.sb=stepBar(root,2);
 d.card=D(root,'left:70px;top:690px;width:940px;height:690px','','card ltc');
 D(d.card,'left:46px;top:32px','3 · INSURANCE + APPOINTMENT','lab');
 D(d.card,'left:46px;top:76px;font-size:60px;font-weight:800;color:'+INK,'Cover + slot');
 d.shield=D(d.card,`left:70px;top:230px;width:300px;height:340px;background:linear-gradient(160deg,#3E9A64,#1D4A33);clip-path:polygon(50% 0,100% 14%,100% 56%,50% 100%,0 56%,0 14%);box-shadow:0 10px 20px rgba(0,0,0,.2)`);
 D(d.shield,'left:120px;top:88px;width:60px;height:150px;border-radius:12px;background:#fff');D(d.shield,'left:75px;top:133px;width:150px;height:60px;border-radius:12px;background:#fff');
 D(d.card,'left:46px;top:584px;width:348px;text-align:center;font-weight:800;font-size:36px;color:'+INK,'Health cover');
 d.stk=D(d.card,`left:300px;top:200px;width:80px;height:80px;border-radius:50%;background:${MINT};color:${INK};font-size:52px;font-weight:800;display:flex;align-items:center;justify-content:center;opacity:0;z-index:3`,'✓');
 d.cal=D(d.card,'left:440px;top:220px;width:454px;height:400px;border-radius:26px;background:#F6EEDF;border:3px solid #E3D8BF');
 D(d.cal,'left:26px;top:20px','EMBASSY SLOT','lab');
 d.cells=[];for(let i=0;i<28;i++){d.cells.push(D(d.cal,`left:${26+(i%7)*58}px;top:${80+Math.floor(i/7)*68}px;width:48px;height:56px;border-radius:12px;background:#E3D8BF`))}
 d.chip=mkChip(d.card,'book early','left:520px;top:620px;opacity:0',GOLD,INK,34);
 d.cu=cursor(root);d.rp=ripple(root,0,0);
 return d},(c,t)=>{const a=CS[14],T=t-a;updStepBar(c.sb,2,true,t,a);
 c.card.style.opacity=clamp(pr(t,a+.2,.2));c.card.style.transform=`translateY(${(1-eb(pr(t,a+.2,.5)))*70}px)`;
 const sp=eb(pr(T,.7,.5));c.shield.style.transform=`scale(${.6+.4*sp})`;c.shield.style.opacity=clamp(pr(T,.7,.2));
 pop(c.stk,T,2.6,.4);
 const cp=eb(pr(T,1.2,.5));c.cal.style.opacity=clamp(pr(T,1.2,.2));c.cal.style.transform=`translateY(${(1-cp)*50}px)`;
 c.cells.forEach((e,i)=>{const picked=i===9&&T>=4.2;e.style.background=picked?GOLD:(i<7||i%7==6||i%7==5?'#E8DEC8':'#E3D8BF');e.style.transform=picked?`scale(${1+.15*Math.sin(clamp((T-4.2)*3,0,1)*Math.PI)})`:'scale(1)';e.style.boxShadow=picked?'0 0 20px rgba(235,181,74,.8)':'none'});
 pop(c.chip,T,5.4,.4);
 moveCursor(c.cu,t,[[a+2.9,900,820],[a+4.2,709,1113]]);c.cu.style.opacity=(T>2.9&&T<5.8)?clamp(pr(T,2.9,.2)):0;
 c.rp.style.left=(709-30)+'px';c.rp.style.top=(1113-30)+'px';updRipple(c.rp,t,a+4.3)});

/* ===== 9 Payoff: admitted vs visa-ready scale ===== */
scene(9,root=>{const d={};
 d.post=D(root,'left:520px;top:900px;width:40px;height:420px;background:linear-gradient(90deg,#CFE0CF,#fff);border-radius:20px');
 d.base=D(root,'left:340px;top:1300px;width:400px;height:50px;border-radius:24px;background:#CFE0CF');
 d.beam=D(root,'left:140px;top:880px;width:800px;height:30px;transform-origin:50% 50%');D(d.beam,'left:0;top:0;width:800px;height:30px;border-radius:15px;background:linear-gradient(180deg,#fff,#C8B58A)');
 d.pl=D(d.beam,'left:-10px;top:30px;width:240px;height:0');d.pr=D(d.beam,'left:570px;top:30px;width:240px;height:0');
 [d.pl,d.pr].forEach(p=>{D(p,'left:36px;top:0;width:3px;height:150px;background:#C8B58A');D(p,'left:200px;top:0;width:3px;height:150px;background:#C8B58A');D(p,'left:0;top:150px;width:240px;height:26px;border-radius:0 0 120px 120px;background:#fff')});
 d.ltr=D(d.pl,`left:60px;top:70px;width:120px;height:80px;border-radius:8px;background:#fff;border:4px solid ${GOLD}`);D(d.ltr,`left:24px;top:22px;width:72px;height:10px;border-radius:5px;background:#E3D8BF`);D(d.ltr,`left:24px;top:44px;width:48px;height:10px;border-radius:5px;background:#E3D8BF`);
 d.clar=D(d.pr,'left:10px;top:20px;width:220px;height:130px;border-radius:18px;background:'+MINT+';color:'+INK+';font-weight:800;font-size:40px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(143,209,168,.7)','visa-ready');
 d.l1=D(root,'left:100px;top:700px;font-weight:800;font-size:50px;color:#fff;opacity:.9','admitted');d.l2=D(root,'left:700px;top:700px;font-weight:800;font-size:50px;color:'+MINT,'visa-ready');
 d.conf=[];for(let i=0;i<26;i++)d.conf.push({el:D(root,`left:540px;top:900px;width:${14+hash(i,1,5)*14}px;height:${14+hash(i,2,5)*14}px;background:${[GOLD,MINT,CORAL,'#fff'][i%4]};border-radius:3px;opacity:0`),vx:(hash(i,3,5)-.5)*900,vy:-(300+hash(i,4,5)*600),r:hash(i,6,5)*720});
 return d},(c,t)=>{const a=CS[16],T=t-a;
 const tilt=T<CS[17]-a?-9:lerp(-9,12,el(pr(T,CS[17]-a-.1,.9)));c.beam.style.transform=`rotate(${tilt}deg)`;[c.pl,c.pr].forEach(p=>{p.style.transformOrigin='120px 0';p.style.transform=`rotate(${-tilt}deg)`});
 c.beam.style.opacity=clamp(pr(T,.2,.3));[c.post,c.base].forEach(e=>e.style.opacity=clamp(pr(T,.2,.3)));[c.l1,c.l2].forEach(e=>e.style.opacity=.9*clamp(pr(T,.5,.3)));
 const cb=CS[17]+.4;c.conf.forEach(o=>{const p=pr(t,cb,1.4);o.el.style.opacity=p>0&&p<1?1-p*p:0;o.el.style.transform=`translate(${o.vx*p}px,${o.vy*p+900*p*p}px) rotate(${o.r*p}deg)`})});

/* ===== 10 CTA ===== */
scene(10,root=>{const d={};
 d.ph=D(root,'left:150px;top:600px;width:640px;height:780px;border-radius:70px;background:#10281D;border:10px solid #fff;box-shadow:0 40px 80px rgba(2,20,40,.45);overflow:hidden');
 D(d.ph,'left:200px;top:18px;width:240px;height:34px;border-radius:17px;background:#000');
 D(d.ph,'left:30px;top:90px;width:580px;height:110px;border-radius:55px;background:#fff;display:flex;align-items:center;justify-content:center','<img src="logo.png" style="height:74px">');
 D(d.ph,'left:0;top:230px;width:640px;text-align:center;font-weight:700;font-size:40px;color:#BFE3C9','vvisa.in');
 d.b1=D(d.ph,'left:40px;top:340px;width:420px;padding:22px 28px;border-radius:30px 30px 30px 6px;background:#1D4A33;color:#fff;font-size:34px;font-weight:600','Want a simple checklist?');
 d.b2=D(d.ph,'left:200px;top:480px;width:400px;padding:22px 28px;border-radius:30px 30px 6px 30px;background:'+MINT+';color:'+INK+';font-size:46px;font-weight:800;text-align:center','START');
 d.in=D(d.ph,'left:30px;top:650px;width:580px;height:80px;border-radius:40px;background:#fff;color:#10281D;font-size:34px;line-height:80px;padding:0 30px;font-weight:600','');
 d.big=D(root,`left:70px;top:1400px;width:640px;height:116px;border-radius:60px;background:${GOLD};color:${INK};font-weight:800;font-size:66px;display:flex;align-items:center;justify-content:center;letter-spacing:4px;box-shadow:0 0 0 0 rgba(235,181,74,.6)`,'DM START');
 d.site=D(root,'left:70px;top:1540px;width:640px;text-align:center;font-weight:700;font-size:44px;color:#fff;opacity:.95','vvisa.in');
 return d},(c,t)=>{const a=CS[18],T=t-a;
 c.ph.style.opacity=clamp(pr(T,.2,.2));c.ph.style.transform=`translateY(${(1-eb(pr(T,.2,.6)))*90}px)`;
 pop(c.b1,T,.8,.4);pop(c.b2,T,2.3,.4);
 const tx='START';c.in.textContent=T>1.4&&T<2.3?tx.slice(0,Math.floor(pr(T,1.4,.7)*tx.length)):'';
 pop(c.big,T,.9,.5);const pz=Math.sin(T*5)*.5+.5;c.big.style.boxShadow=`0 0 ${40*pz}px ${14*pz}px rgba(235,181,74,.55)`;c.big.style.transform+=` scale(${1+.03*pz})`;
 c.site.style.opacity=.95*clamp(pr(T,1.2,.3))});

