const P={};
const CARD='background:var(--card);border:2px solid var(--line);box-shadow:var(--shadow);';
function chip(p,css,txt){return h(p,'display:inline-flex;align-items:center;gap:10px;border-radius:999px;padding:10px 26px;font:600 34px Poppins;'+css,txt)}
function tick(p,css){const c=h(p,'width:70px;height:70px;border-radius:50%;background:var(--acc);display:flex;align-items:center;justify-content:center;'+css,'<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>');return c}
function cross(p,css){return h(p,'width:70px;height:70px;border-radius:50%;background:var(--bad);display:flex;align-items:center;justify-content:center;'+css,'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.8" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>')}
function stampEl(p,css,txt,col){return h(p,`position:absolute;border:10px solid ${col};color:${col};border-radius:22px;padding:6px 30px;font:900 64px Poppins;letter-spacing:.04em;white-space:nowrap;background:transparent;${css}`,txt)}

// 1. globe + orbiting flags
P.globe=(f,o,s,e)=>{
  const orb=h(f,'position:absolute;left:100px;top:100px;width:800px;height:800px');
  A(orb,[{transform:'rotate(0deg)'},{transform:'rotate(100deg)'}],{s,d:e-s,e:'linear'});
  h(orb,'position:absolute;left:30px;top:30px;width:740px;height:740px;border-radius:50%;border:4px dashed var(--line)');
  const fl=o.flags||[];
  fl.forEach((x,k)=>{const slot=h(orb,`position:absolute;left:400px;top:400px;width:0;height:0;transform:rotate(${k*360/fl.length}deg)`);
    const pos=h(slot,'position:absolute;left:-65px;top:-445px;width:130px;height:130px');
    const c=h(pos,CARD+'width:130px;height:130px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:72px;border-width:3px');c.className='emoji';c.style.fontFamily='"Noto Color Emoji"';c.textContent=x;
    const w=h(pos,'position:absolute;inset:0');w.appendChild(c);
    A(c,[{transform:`rotate(${-k*360/fl.length}deg) scale(.1)`,opacity:0},{transform:`rotate(${-k*360/fl.length}deg) scale(1)`,opacity:1}],{s:s+.1+k*.12,d:.45,e:BACK});
    sfx(s+.1+k*.12,'pop');
  });
  const g=h(f,'position:absolute;left:300px;top:300px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle at 35% 30%,var(--acc2),var(--acc));box-shadow:var(--shadow);display:flex;align-items:center;justify-content:center');
  em(g,'font-size:250px','🌍');pop(g,s,.55);
  const q=h(f,'position:absolute;left:640px;top:250px;width:170px;height:170px;border-radius:50%;background:var(--warn);color:#fff;font:900 120px/170px Poppins;text-align:center;box-shadow:var(--shadow)','?');
  pop(q,s+.7,.5);sfx(s+.7,'pop');
};

// 2. country card (pros / catch / fit meter)
P.countryCard=(f,o,s,e)=>{
  const row=h(f,'position:absolute;left:0;right:0;top:10px;display:flex;justify-content:center;gap:20px');
  o.all.forEach((fl,i)=>{const c=h(row,CARD+`width:122px;height:122px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:66px;border:5px solid ${i==o.idx?'var(--acc)':'var(--line)'};opacity:${i<=o.idx?1:.45}`);em(c,'font-size:66px',fl);pop(c,s+i*.07,.4);});
  const c=h(f,'position:absolute;left:50px;top:190px;width:900px;height:740px;border-radius:48px;'+CARD);
  A(c,[{transform:'translateX(380px) rotate(7deg)',opacity:0},{transform:'translateX(0) rotate(0deg)',opacity:1}],{s:s+.05,d:.6,e:BACK});
  const fg=h(c,'position:absolute;left:40px;top:34px;width:190px;height:190px;border-radius:44px;background:var(--bg,#0001);display:flex;align-items:center;justify-content:center');fg.style.background='var(--line)';em(fg,'font-size:128px',o.flag);
  h(c,'position:absolute;left:260px;top:44px;font:800 88px/1 Poppins;color:var(--ink)',o.name);
  h(c,'position:absolute;left:262px;top:148px;font:600 34px Poppins;color:var(--mut);letter-spacing:.06em',o.sub||'');
  const r1=h(c,'position:absolute;left:40px;right:40px;top:262px;height:150px;border-radius:30px;background:color-mix(in srgb,var(--acc) 14%,transparent);display:flex;align-items:center;gap:26px;padding-left:26px');
  tick(r1,'flex:none');const t1=h(r1,'','');h(t1,'font:600 28px Poppins;color:var(--acc);letter-spacing:.1em','BEST FOR');h(t1,'font:700 50px/1.1 Poppins;color:var(--ink)',o.good);
  rise(r1,s+.5,.45,50);sfx(s+.55,'pop');
  const r2=h(c,'position:absolute;left:40px;right:40px;top:432px;height:150px;border-radius:30px;background:color-mix(in srgb,var(--bad) 14%,transparent);display:flex;align-items:center;gap:26px;padding-left:26px');
  const x=cross(r2,'flex:none');const t2=h(r2,'','');h(t2,'font:600 28px Poppins;color:var(--bad);letter-spacing:.1em','THE CATCH');h(t2,'font:700 50px/1.1 Poppins;color:var(--ink)',o.bad);
  rise(r2,s+1.2,.45,50);sfx(s+1.25,'stamp');
  const wr=h(c,'position:absolute;inset:0;pointer-events:none');shake(wr,s+1.3,.5);
  const m=h(c,'position:absolute;left:40px;right:40px;top:626px;height:34px;border-radius:17px;background:var(--line)');
  const mf=h(m,'height:100%;border-radius:17px;background:linear-gradient(90deg,var(--acc),var(--acc2));width:0');grow(mf,'width','0%',(o.fit*100)+'%',s+.8,1.1);
  h(c,'position:absolute;left:40px;top:672px;font:600 28px Poppins;color:var(--mut);letter-spacing:.1em',o.fitLabel||'DEPENDS ON YOUR PROFILE');
};

// 3. equation cards
P.equation=(f,o,s,e)=>{
  const n=o.items.length,W=250,gap=(1000-n*W)/(n-1);
  o.items.forEach((it,i)=>{
    const last=i==n-1,x=i*(W+gap);
    const c=h(f,CARD+`position:absolute;left:${x}px;top:290px;width:${W}px;height:${last?470:420}px;border-radius:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px;text-align:center;${last?'background:var(--acc);border-color:var(--acc);margin-top:-25px;':''}`);
    em(c,'font-size:120px',it.e);h(c,`font:800 38px/1.15 Poppins;color:${last?'#fff':'var(--ink)'};padding:0 14px`,it.t);
    pop(c,s+.2+i*.55,.5);sfx(s+.2+i*.55,last?'ding':'pop');
    if(i<n-1){const op=h(f,`position:absolute;left:${x+W+gap/2-40}px;top:455px;width:80px;height:80px;font:800 80px/80px Poppins;color:var(--mut);text-align:center`,i==n-2?'=':'+');pop(op,s+.45+i*.55,.35)}
  });
};

// 4. CTA variants
P.cta=(f,o,s,e)=>{
  if(o.kind=='save'){
    const c=h(f,CARD+'position:absolute;left:150px;top:150px;width:700px;height:620px;border-radius:56px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px');
    pop(c,s,.5);
    const bk=h(c,'width:200px;height:260px','<svg viewBox="0 0 24 24" width="200" height="260" fill="var(--acc)"><path d="M6 2h12a1 1 0 011 1v19l-7-4.5L5 22V3a1 1 0 011-1z"/></svg>');
    A(bk,[{transform:'scale(1) rotate(0)'},{transform:'scale(1.12) rotate(-6deg)'},{transform:'scale(1) rotate(0)'}],{s:s+.5,d:.7,e:'ease-in-out'});
    h(c,'font:800 62px Poppins;color:var(--ink);letter-spacing:.02em',o.title||'SAVE THIS POST');sfx(s+.9,'ding');
    for(let i=0;i<6;i++){const sp=em(f,`position:absolute;left:${200+i*110}px;top:760px;font-size:56px`,i%2?'✨':'📌');A(sp,[{transform:'translateY(0)',opacity:0},{transform:`translateY(${-300-i*30}px)`,opacity:1}],{s:s+.6+i*.1,d:1.0,e:'ease-out'})}
  }else{
    const c=h(f,CARD+'position:absolute;left:60px;top:150px;width:880px;height:560px;border-radius:52px');pop(c,s,.5);
    h(c,'position:absolute;left:44px;top:36px;font:700 44px Poppins;color:var(--ink)',o.kind=='dm'?'💬 New message':'💬 Add a comment…').className='emoji0';
    const av=h(c,'position:absolute;left:44px;top:140px;width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,var(--acc),var(--acc2))');
    const bx=h(c,'position:absolute;left:170px;top:130px;right:44px;height:130px;border-radius:65px;border:3px solid var(--line);display:flex;align-items:center;padding-left:38px;font:600 44px Poppins;color:var(--ink);overflow:hidden;white-space:nowrap');
    typeText(bx,o.text,s+.5,Math.max(.9,Math.min(2.2,(e-s)*.45)),true);
    const bt=h(c,'position:absolute;right:44px;top:310px;height:120px;padding:0 60px;border-radius:60px;background:var(--acc);color:#fff;font:800 48px/120px Poppins','Send ➤');
    pop(bt,s+1.6,.4);sfx(s+1.6,'ding');
    A(bt,[{filter:'brightness(1)'},{filter:'brightness(1.25)'},{filter:'brightness(1)'}],{s:s+2.0,d:.8,e:'ease-in-out'});
    h(c,'position:absolute;left:44px;top:455px;font:600 36px Poppins;color:var(--mut)',o.sub||'');
    for(let i=0;i<5;i++){const sp=em(f,`position:absolute;left:${120+i*170}px;top:770px;font-size:64px`,['❤️','🔥','👏','💬','🙌'][i]);A(sp,[{transform:'translateY(0) scale(.5)',opacity:0},{transform:`translateY(${-40-(i%2)*18}px) scale(1)`,opacity:1}],{s:s+1.9+i*.15,d:.8,e:'ease-out'})}
  }
  if(o.contact){const p=h(f,'position:absolute;left:150px;right:150px;top:840px;height:110px;border-radius:55px;background:var(--acc);color:#fff;font:700 42px/110px Poppins;text-align:center;box-shadow:var(--shadow)','📞 WhatsApp +91 8610648309');rise(p,s+.9,.5,60);}
};

// 5. stacked bar (tuition vs hidden costs)
P.stackbar=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:40px;top:200px;width:920px;height:620px;border-radius:50px');pop(c,s,.5);
  h(c,'position:absolute;left:50px;top:40px;font:700 40px Poppins;color:var(--mut);letter-spacing:.08em','REAL COST OF STUDY ABROAD');
  const tr=h(c,'position:absolute;left:50px;top:170px;width:820px;height:170px;border-radius:30px;background:var(--line);overflow:hidden;display:flex');
  const a=h(tr,'height:100%;background:var(--acc);display:flex;align-items:center;justify-content:center;font:800 46px Poppins;color:#fff;overflow:hidden;white-space:nowrap','TUITION');grow(a,'width','0px','330px',s+.4,.7);
  const b=h(tr,'height:100%;background:repeating-linear-gradient(135deg,var(--bad) 0 26px,color-mix(in srgb,var(--bad) 70%,#000) 26px 52px);display:flex;align-items:center;justify-content:center;font:800 46px Poppins;color:#fff;overflow:hidden;white-space:nowrap','HIDDEN ?');grow(b,'width','0px','490px',s+1.2,1.0);
  sfx(s+1.2,'tick');
  h(c,'position:absolute;left:50px;top:370px;width:330px;text-align:center;font:600 34px Poppins;color:var(--mut)','what you plan for');
  h(c,'position:absolute;left:380px;width:490px;top:370px;text-align:center;font:600 34px Poppins;color:var(--bad)','what actually hits you');
  const st=stampEl(c,'left:150px;top:450px;font-size:70px','NOT EVEN HALF!','var(--bad)');stamp(st,s+2.0,-6);sfx(s+2.0,'stamp');
};

// 6. receipt of costs
P.receipt=(f,o,s,e)=>{
  const it=o.items,n=it.length,act=o.active;
  const c=h(f,CARD+'position:absolute;left:50px;top:80px;width:900px;height:860px;border-radius:44px');
  pop(c,s,.45);
  h(c,'position:absolute;left:46px;top:30px;font:800 42px Poppins;color:var(--ink);letter-spacing:.04em','🧾 MONTH-ONE COSTS');
  const bar=h(c,'position:absolute;left:46px;right:46px;top:760px;height:30px;border-radius:15px;background:var(--line)');
  let cum=0,tot=it.reduce((a,x)=>a+x.hi,0);
  it.forEach((x,i)=>{
    const y=120+i*128,vis=o.total||i<=act,fresh=!o.total&&i==act,t0=s+(fresh?.25:0);
    const r=h(c,`position:absolute;left:36px;right:36px;top:${y}px;height:112px;border-radius:26px;display:flex;align-items:center;gap:22px;padding:0 24px;${vis?'background:color-mix(in srgb,var(--acc) 10%,transparent)':'border:3px dashed var(--line)'}`);
    if(vis){em(r,'font-size:62px',x.e);h(r,'flex:1;font:700 38px/1.1 Poppins;color:var(--ink)',x.t);const am=h(r,'font:800 46px Poppins;color:var(--acc);white-space:nowrap','');
      if(fresh){slideX(r,t0,420,.5);countUp(am,0,1,t0+.2,.9,p=>`₹${Math.round(x.lo*p)}–${Math.round(x.hi*p)}K`);sfx(t0+.3,'coin');sfx(t0+.9,'coin')}
      else am.textContent=`₹${x.lo}–${x.hi}K`}
    if(vis&&i<=(o.total?n:act)){cum+=x.hi}
  });
  const frac=o.total?1:(it.slice(0,act+1).reduce((a,x)=>a+x.hi,0)/tot);
  const prev=act>0&&!o.total?(it.slice(0,act).reduce((a,x)=>a+x.hi,0)/tot):0;
  const bf=h(bar,'height:100%;border-radius:15px;background:linear-gradient(90deg,var(--warn),var(--bad));width:0');grow(bf,'width',(prev*100)+'%',(frac*100)+'%',s+.5,.9);
  if(o.total){const t=h(f,'position:absolute;left:50px;right:50px;top:960px;text-align:center;font:900 92px Poppins;color:var(--bad)','');countUp(t,0,1,s+.4,1.2,p=>`₹${Math.round(40*p)}–${Math.round(60*p)}K`);rise(t,s+.3,.5,40);sfx(s+.5,'coin');sfx(s+1.6,'stamp');
    const st=stampEl(f,'left:230px;top:1040px;font-size:56px','⚠ IN MONTH ONE','var(--bad)');stamp(st,s+1.7,-5)}
};

// 7. gauge
P.gauge=(f,o,s,e)=>{
  const nm=h(f,'position:absolute;left:0;right:0;top:0;display:flex;align-items:center;justify-content:center;gap:26px');
  const fl=h(nm,CARD+'width:130px;height:130px;border-radius:50%;display:flex;align-items:center;justify-content:center');em(fl,'font-size:76px',o.flag);
  h(nm,'font:800 84px Poppins;color:var(--ink)',o.name);pop(nm,s,.45);
  const R=230,C=2*Math.PI*R,wrap=h(f,'position:absolute;left:190px;top:190px;width:620px;height:620px');
  wrap.innerHTML=`<svg width="620" height="620" viewBox="0 0 620 620" style="transform:rotate(-90deg)"><circle cx="310" cy="310" r="${R}" fill="none" stroke="var(--line)" stroke-width="46"/><circle id="g" cx="310" cy="310" r="${R}" fill="none" stroke="var(--acc)" stroke-width="46" stroke-linecap="round" stroke-dasharray="${C}" stroke-dashoffset="${C}"/></svg>`;
  const ring=wrap.querySelector('#g');A(ring,[{strokeDashoffset:C},{strokeDashoffset:C*(1-o.value/o.max)}],{s:s+.2,d:1.4,e:'cubic-bezier(.3,.7,.2,1)'});
  pop(wrap,s,.5);
  const ct=h(wrap,'position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center');
  const big=h(ct,'font:900 '+(o.text?150:210)+'px/1 Poppins;color:var(--ink)','');
  if(o.text)big.textContent=o.text;else countUp(big,0,o.value,s+.2,1.2);
  h(ct,'font:700 31px Poppins;color:var(--acc);letter-spacing:.03em;margin-top:6px;text-align:center;white-space:nowrap',o.unit);
  sfx(s+.3,'tick');sfx(s+1.3,'ding');
  const sub=h(f,'position:absolute;left:60px;right:60px;top:860px;text-align:center;font:600 42px/1.25 Poppins;color:var(--mut)',o.sub||'');rise(sub,s+.9,.5,40);
};

// 8. scholarship card (+ fan hook)
P.scholar=(f,o,s,e)=>{
  if(o.fan){
    for(let i=0;i<5;i++){const a=(i-2)*13;const c=h(f,CARD+`position:absolute;left:300px;top:160px;width:400px;height:560px;border-radius:40px;display:flex;align-items:center;justify-content:center;transform-origin:50% 120%`);
      em(c,'font-size:190px',['🎓','📜','🏅','🌍','💰'][i]);A(c,[{transform:'rotate(0deg) translateY(300px)',opacity:0},{transform:`rotate(${a}deg) translateY(0)`,opacity:1}],{s:s+.1+i*.12,d:.6,e:BACK});sfx(s+.1+i*.12,'card')}
    const st=stampEl(f,'left:120px;top:800px;font-size:80px','UNCLAIMED','var(--bad)');stamp(st,s+1.0,-8);sfx(s+1.0,'stamp');return}
  for(let k=1;k<=Math.min(o.idx,3);k++){h(f,CARD+`position:absolute;left:${70+k*14}px;top:${120-k*34}px;width:${860-k*28}px;height:700px;border-radius:48px;opacity:${.7-k*.15}`)}
  const c=h(f,CARD+'position:absolute;left:70px;top:130px;width:860px;height:730px;border-radius:50px');
  A(c,[{transform:'translateY(700px) rotate(-6deg)',opacity:0},{transform:'translateY(0) rotate(0deg)',opacity:1}],{s:s+.05,d:.65,e:BACK});
  h(c,`position:absolute;left:44px;top:34px;font:700 36px Poppins;color:var(--mut);letter-spacing:.12em`,`#${o.idx+1} OF ${o.total}`);
  const fg=h(c,'position:absolute;right:44px;top:24px;width:120px;height:120px;border-radius:30px;background:var(--line);display:flex;align-items:center;justify-content:center');em(fg,'font-size:76px',o.flag);
  const fs=Math.min(130,Math.floor(560/(o.name.length*.64)));
  h(c,`position:absolute;left:44px;top:${150+(130-fs)/2}px;font:900 ${fs}px/1.1 Poppins;color:var(--ink);letter-spacing:-.02em;white-space:nowrap`,o.name);
  h(c,'position:absolute;left:46px;top:300px;width:520px;font:600 36px/1.2 Poppins;color:var(--acc)',o.sub);
  const g=em(c,'position:absolute;right:50px;top:200px;font-size:170px','🎓');A(g,[{transform:'translateY(0) rotate(-8deg)'},{transform:'translateY(-18px) rotate(8deg)'}],{s:s+.5,d:Math.max(e-s,1),e:'ease-in-out'});
  const pr=h(c,'position:absolute;left:44px;right:44px;top:420px;display:flex;flex-wrap:wrap;gap:16px');
  (o.perks||[]).forEach((p,i)=>{const ch=chip(pr,'background:color-mix(in srgb,var(--acc) 14%,transparent);color:var(--ink)',(p.e?`<span class="emoji" style="font-family:'Noto Color Emoji'">${p.e}</span>`:'')+p.t);pop(ch,s+.6+i*.2,.35);sfx(s+.6+i*.2,'pop')});
  const st=stampEl(c,'left:70px;top:590px;font-size:58px',o.badge,'var(--acc)');stamp(st,s+1.3,-5);sfx(s+1.3,'stamp');
};

// 9. calendar (apply early)
P.calendar=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:60px;top:110px;width:880px;height:780px;border-radius:50px');pop(c,s,.5);
  h(c,'position:absolute;left:50px;top:30px;font:800 54px Poppins;color:var(--ink)',o.title||'NEXT INTAKE');
  const chp=chip(c,'position:absolute;right:44px;top:30px;background:var(--acc);color:#fff;font-size:30px',o.chip||'EVERY YEAR');
  const days=['M','T','W','T','F','S','S'];
  days.forEach((d,i)=>h(c,`position:absolute;left:${44+i*114}px;top:130px;width:100px;text-align:center;font:700 32px Poppins;color:var(--mut)`,d));
  for(let r=0;r<5;r++)for(let k=0;k<7;k++){const n=r*7+k+1,tg=n==(o.target||23),pa=n<(o.target||23);
    const cell=h(c,`position:absolute;left:${44+k*114}px;top:${190+r*108}px;width:100px;height:92px;border-radius:24px;display:flex;align-items:center;justify-content:center;font:700 40px Poppins;color:${tg?'#fff':pa?'var(--mut)':'var(--ink)'};background:${tg?'var(--acc)':'transparent'};${pa?'opacity:.5':''}`,n<=31?String(n):'');
    pop(cell,s+.15+(r*7+k)*.012,.3);
    if(pa&&n<=(o.target||23)-1){const x=h(cell,'position:absolute;left:12px;right:12px;top:44px;height:5px;background:var(--bad);border-radius:3px;transform-origin:0 50%');A(x,[{transform:'scaleX(0)'},{transform:'scaleX(1)'}],{s:s+.9+(n)*.03,d:.25,e:'linear'})}
    if(tg){const ring=h(cell,'position:absolute;left:-14px;top:-14px;right:-14px;bottom:-14px;border-radius:30px;border:5px solid var(--acc)');A(ring,[{transform:'scale(1)',opacity:.9},{transform:'scale(1.5)',opacity:0}],{s:s+1.2,d:.9,e:'ease-out'});
      const bell=em(cell,'position:absolute;left:12px;top:-70px;font-size:70px','⏰');pop(bell,s+1.3,.4);sfx(s+1.3,'ding')}}
  const st=stampEl(f,'left:200px;top:930px;font-size:66px',o.stamp||'APPLY EARLY','var(--acc)');stamp(st,s+1.9,-4);sfx(s+1.9,'stamp');
};

// 10. toggle list
P.toggles=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:50px;top:100px;width:900px;height:800px;border-radius:50px');pop(c,s,.5);
  const hd=h(c,'position:absolute;left:44px;top:30px;display:flex;align-items:center;gap:24px');
  const fg=h(hd,'width:124px;height:124px;border-radius:32px;background:var(--line);display:flex;align-items:center;justify-content:center');em(fg,'font-size:78px',o.flag);
  const tt=h(hd,'');h(tt,'font:800 74px/1 Poppins;color:var(--ink)',o.name);h(tt,'font:600 34px Poppins;color:var(--mut);margin-top:8px;letter-spacing:.08em',o.sub||'');
  const span=Math.max(e-s-1.2,1.2);
  o.rows.forEach((r,i)=>{
    const y=200+i*190,row=h(c,`position:absolute;left:40px;right:40px;top:${y}px;height:160px;border-radius:32px;background:color-mix(in srgb,var(--ink) 5%,transparent);display:flex;align-items:center;padding:0 30px;gap:24px`);
    const tx=h(row,'flex:1');h(tx,'font:700 46px/1.1 Poppins;color:var(--ink)',r.t);if(r.s)h(tx,'font:600 30px Poppins;color:var(--mut);margin-top:6px',r.s);
    const tg=h(row,'width:170px;height:92px;border-radius:46px;background:var(--line);position:relative;flex:none');
    const kn=h(tg,'position:absolute;left:8px;top:8px;width:76px;height:76px;border-radius:50%;background:#fff;box-shadow:0 4px 10px rgba(0,0,0,.3)');
    const t1=s+.5+i*(span/o.rows.length);
    A(tg,[{background:'#8884'},{background:'var(--acc)'}],{s:t1,d:.25,e:'linear'});
    A(kn,[{transform:'translateX(0)'},{transform:'translateX(78px)'}],{s:t1,d:.3,e:BACK});
    rise(row,s+.25+i*.15,.45,50);sfx(t1+.1,'tick');
    const ck=tick(row,'flex:none;width:64px;height:64px');pop(ck,t1+.25,.35);
  });
  if(o.note){const n=h(f,'position:absolute;left:50px;right:50px;top:930px;text-align:center;font:700 44px Poppins;color:var(--mut)',o.note);rise(n,s+1,.5,40)}
};

// 11. browser window
P.browser=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:50px;top:90px;width:900px;height:820px;border-radius:44px;overflow:hidden');pop(c,s,.5);
  const bar=h(c,'position:absolute;left:0;right:0;top:0;height:110px;background:color-mix(in srgb,var(--ink) 8%,transparent);display:flex;align-items:center;gap:14px;padding:0 30px');
  ['#ff5f57','#febc2e','#28c840'].forEach(x=>h(bar,`width:26px;height:26px;border-radius:50%;background:${x}`));
  const url=h(bar,'flex:1;height:66px;border-radius:33px;background:var(--card);border:2px solid var(--line);display:flex;align-items:center;padding:0 26px;font:600 30px Poppins;color:var(--mut);margin-left:14px;overflow:hidden;white-space:nowrap','');
  typeText(url,'🔒 '+o.url,s+.4,1.3,false);
  h(c,'position:absolute;left:44px;top:150px;font:800 52px Poppins;color:var(--ink)',o.title);
  o.rows.forEach((r,i)=>{const y=260+i*150,t1=s+1.5+i*.55;
    const row=h(c,`position:absolute;left:40px;right:40px;top:${y}px;height:124px;border-radius:28px;border:3px solid ${r.hl?'var(--acc)':'var(--line)'};display:flex;align-items:center;padding:0 28px;gap:24px;${r.hl?'background:color-mix(in srgb,var(--acc) 12%,transparent)':''}`);
    h(row,'flex:1;font:700 40px/1.1 Poppins;color:var(--ink)',r.t);
    const ic=r.bad?cross(row,'flex:none;width:64px;height:64px'):tick(row,'flex:none;width:64px;height:64px');pop(ic,t1,.35);rise(row,t1-.1,.4,40);sfx(t1,'tick')});
  const mg=em(f,'position:absolute;left:620px;top:420px;font-size:170px','🔍');
  A(mg,[{transform:'translate(0,0) scale(.2)',opacity:0},{transform:'translate(-120px,60px) scale(1)',opacity:1}],{s:s+1.4,d:.6,e:BACK});
  const st=stampEl(f,'left:140px;top:930px;font-size:60px',o.stamp,'var(--acc)');stamp(st,s+3.0,-4);sfx(s+3.0,'stamp');
};

// 12. progress (fails at final stage)
P.progress=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:50px;top:140px;width:900px;height:640px;border-radius:50px');pop(c,s,.5);
  h(c,'position:absolute;left:50px;top:36px;font:800 46px Poppins;color:var(--ink)',o.title);
  const n=o.steps.length,x0=110,gap=(900-2*x0)/(n-1);
  h(c,`position:absolute;left:${x0}px;top:250px;width:${900-2*x0}px;height:14px;border-radius:7px;background:var(--line)`);
  const ln=h(c,`position:absolute;left:${x0}px;top:250px;height:14px;border-radius:7px;background:var(--acc);width:0`);grow(ln,'width','0px',(gap*(n-1))+'px',s+.5,2.2,'linear');
  o.steps.forEach((st,i)=>{const last=i==n-1,t1=s+.5+i*(2.2/(n-1))*(last?1:1)-(last?0:0);
    const nd=h(c,`position:absolute;left:${x0+i*gap-42}px;top:215px;width:84px;height:84px;border-radius:50%;background:${last?'var(--bad)':'var(--acc)'};display:flex;align-items:center;justify-content:center;color:#fff;font:800 40px Poppins`,last?'✕':'✓');
    pop(nd,t1,.35);sfx(t1,last?'buzz':'tick');
    h(c,`position:absolute;left:${x0+i*gap-80}px;top:325px;width:160px;text-align:center;font:600 28px Poppins;color:${last?'var(--bad)':'var(--mut)'}`,st)});
  const stp=stampEl(c,'left:150px;top:430px;font-size:84px',o.stamp||'REJECTED','var(--bad)');stamp(stp,s+2.9,-6);sfx(s+2.9,'stamp');
  const wr=c;shake(h(c,'position:absolute;inset:0;pointer-events:none'),s+3.0,.5);
};

// 13. strike + yes
P.strike=(f,o,s,e)=>{
  const w=h(f,'position:absolute;left:0;right:0;top:170px;text-align:center;font:900 280px/1 Poppins;color:var(--ink);letter-spacing:-.03em',o.word);pop(w,s,.5);
  const ln=h(f,'position:absolute;left:90px;right:90px;top:300px;height:26px;border-radius:13px;background:var(--bad);transform-origin:0 50%;transform:rotate(-6deg) scaleX(0)');
  A(ln,[{transform:'rotate(-6deg) scaleX(0)'},{transform:'rotate(-6deg) scaleX(1)'}],{s:s+.7,d:.4,e:'cubic-bezier(.6,0,.3,1)'});sfx(s+.7,'stamp');
  const ck=h(f,'position:absolute;left:350px;top:520px;width:300px;height:300px;border-radius:50%;background:var(--acc);display:flex;align-items:center;justify-content:center;box-shadow:var(--shadow)','<svg width="170" height="170" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>');pop(ck,s+1.2,.55);sfx(s+1.2,'ding');
  const sb=chip(f,'position:absolute;left:120px;right:120px;top:880px;justify-content:center;background:color-mix(in srgb,var(--acc) 16%,transparent);color:var(--ink);font-size:46px;font-weight:800;text-align:center',o.sub);rise(sb,s+1.6,.5,40);
};

// 14. clock
P.clock=(f,o,s,e)=>{
  const c=h(f,'position:absolute;left:190px;top:130px;width:620px;height:620px');
  c.innerHTML=`<svg width="620" height="620" viewBox="0 0 620 620"><circle cx="310" cy="310" r="290" fill="var(--card)" stroke="var(--ink)" stroke-width="12"/>${Array.from({length:12},(_,i)=>`<line x1="310" y1="42" x2="310" y2="${i%3?62:80}" stroke="var(--ink)" stroke-width="${i%3?8:12}" stroke-linecap="round" transform="rotate(${i*30} 310 310)"/>`).join('')}</svg>`;
  pop(c,s,.55);
  const mh=h(c,'position:absolute;left:300px;top:90px;width:20px;height:220px;border-radius:10px;background:var(--acc);transform-origin:50% 100%');A(mh,[{transform:'rotate(0deg)'},{transform:'rotate(720deg)'}],{s:s,d:e-s,e:'linear'});
  const hh=h(c,'position:absolute;left:298px;top:150px;width:24px;height:160px;border-radius:12px;background:var(--ink);transform-origin:50% 100%');A(hh,[{transform:'rotate(40deg)'},{transform:'rotate(100deg)'}],{s:s,d:e-s,e:'linear'});
  h(c,'position:absolute;left:285px;top:285px;width:50px;height:50px;border-radius:50%;background:var(--ink)');
  const q=chip(f,'position:absolute;left:150px;right:150px;top:800px;justify-content:center;background:var(--acc);color:#fff;font-size:56px;font-weight:800',o.label||'HOW MANY HOURS?');pop(q,s+.5,.5);sfx(s+.5,'pop');
  for(let i=0;i<3;i++){const b=em(f,`position:absolute;left:${130+i*620*.45}px;top:${90+i*30}px;font-size:90px`,['💼','⏳','📅'][i]);A(b,[{transform:'translateY(40px) scale(.4)',opacity:0},{transform:'translateY(0) scale(1)',opacity:1}],{s:s+.3+i*.2,d:.5,e:BACK})}
};

// 15. limit bar (breaking limit => risk)
P.limitbar=(f,o,s,e)=>{
  const c=h(f,CARD+'position:absolute;left:50px;top:140px;width:900px;height:700px;border-radius:50px');pop(c,s,.5);
  h(c,'position:absolute;left:50px;top:40px;font:800 46px Poppins;color:var(--ink)','WORK HOURS THIS WEEK');
  const tr=h(c,'position:absolute;left:50px;top:200px;width:800px;height:120px;border-radius:60px;background:var(--line);overflow:hidden');
  const fl=h(tr,'height:100%;border-radius:60px;width:0;background:var(--acc)');
  A(fl,[{width:'0%',background:'#13A95F',offset:0},{width:'70%',background:'#13A95F',offset:.55},{width:'100%',background:'#E5484D',offset:1}],{s:s+.4,d:2.0,e:'cubic-bezier(.4,0,.3,1)'});
  const lim=h(c,'position:absolute;left:610px;top:170px;width:8px;height:180px;background:var(--ink);border-radius:4px');pop(lim,s+.3,.3);
  h(c,'position:absolute;left:560px;top:355px;font:800 32px Poppins;color:var(--ink);letter-spacing:.1em','LIMIT');
  const w=em(c,'position:absolute;left:640px;top:360px;font-size:110px','⚠️');pop(w,s+1.7,.4);sfx(s+1.7,'buzz');
  const st=stampEl(c,'left:130px;top:500px;font-size:66px','VISA AT RISK','var(--bad)');stamp(st,s+2.5,-5);sfx(s+2.5,'stamp');
  shake(h(c,'position:absolute;inset:0;pointer-events:none'),s+2.6,.5);
  h(c,'position:absolute;left:50px;top:405px;font:700 38px Poppins;color:var(--mut)','know your number');
};
