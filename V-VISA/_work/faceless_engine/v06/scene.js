const TH={
 mint:{capPos:190,capAlign:'center',capSize:80,cy:1110,sc:1,trans:'pixel',hero:'color',bgfx:'pixels',cls:'th-mint',head:'pill',
  worlds:{light:{bg:'#EAF3EE',ink:'#0E1A14',mut:'#5C7168',card:'#FFFFFF',line:'#D3E3D9',acc:'#13A95F',acc2:'#8BE3B0',bad:'#E5484D',warn:'#F5A524',shadow:'0 28px 60px rgba(14,60,38,.16)'},
          dark:{bg:'#1B2024',ink:'#F3F8F5',mut:'#8FA39A',card:'#263036',line:'#37444B',acc:'#3DDC8F',acc2:'#1B8F5B',bad:'#FF6B6B',warn:'#FFC247',shadow:'0 28px 60px rgba(0,0,0,.45)'}}},
 green:{capPos:190,capAlign:'center',capSize:80,cy:1110,sc:1,trans:'pixel',hero:'color',bgfx:'spot',cls:'th-green',head:'pill',
  worlds:{dark:{bg:'#08170F',ink:'#F2FBF5',mut:'#7FA591',card:'#10271B',line:'#1E4630',acc:'#2BE87F',acc2:'#12915A',bad:'#FF6B6B',warn:'#FFC247',shadow:'0 28px 60px rgba(0,0,0,.5)'},
          light:{bg:'#F1F6F2',ink:'#0B1A12',mut:'#5C7468',card:'#FFFFFF',line:'#D6E5DB',acc:'#12A862',acc2:'#9BE9BC',bad:'#E5484D',warn:'#F5A524',shadow:'0 28px 60px rgba(14,60,38,.16)'}}},
 teal:{capPos:190,capAlign:'left',capSize:78,cy:1110,sc:1,trans:'wave',hero:'box',bgfx:'stars',cls:'th-teal',head:'pill',
  worlds:{dark:{bg:'#041A33',ink:'#EAF8FF',mut:'#7FB0C9',card:'#0B2D4D',line:'#1D5C86',acc:'#22E3C9',acc2:'#0F8FA0',bad:'#FF6F7D',warn:'#FFC857',shadow:'0 0 0 2px rgba(34,227,201,.45),0 0 60px rgba(34,227,201,.22)'},
          light:{bg:'#DDF3F1',ink:'#06263B',mut:'#4F7F90',card:'#FFFFFF',line:'#BFE3E0',acc:'#0DB6A0',acc2:'#7FE3D6',bad:'#E5484D',warn:'#F5A524',shadow:'0 28px 60px rgba(6,60,70,.18)'}}},
 charcoal:{capPos:1110,capAlign:'left',capSize:74,cy:600,sc:.9,trans:'slat',hero:'color',bgfx:'grid',cls:'th-char',head:'strip',
  worlds:{dark:{bg:'#1A1E26',ink:'#F4F5F7',mut:'#8C94A3',card:'#2A303B',line:'#3A4250',acc:'#FF6A2B',acc2:'#2BC4B4',bad:'#F2547D',warn:'#FFB020',shadow:'0 16px 0 rgba(0,0,0,.35),0 40px 70px rgba(0,0,0,.4)'}}}
};
function worldOf(th,w){return th.worlds[w]||th.worlds.dark||th.worlds.light}
function setVars(el,wd){for(const k in wd)el.style.setProperty('--'+k,wd[k])}

// --- backgrounds (cheap, deterministic) ---
function bgfx(layer,th,wd,world,t0,t1,seed){
  const R=rng(seed*977+3),d=Math.max(t1-t0,.5);
  const L=h(layer,'position:absolute;inset:0;overflow:hidden');
  if(th.bgfx=='pixels'){
    if(world=='light')h(L,`position:absolute;inset:0;background-image:radial-gradient(${wd.line} 3px,transparent 3.5px);background-size:44px 44px;opacity:.9`);
    else {h(L,`position:absolute;inset:0;background:radial-gradient(70% 45% at 50% 85%,rgba(61,220,143,.16),transparent 70%)`);h(L,`position:absolute;inset:0;background-image:linear-gradient(${wd.line} 1px,transparent 1px),linear-gradient(90deg,${wd.line} 1px,transparent 1px);background-size:90px 90px;opacity:.35`)}
    for(let i=0;i<16;i++){const s=14+R()*34,x=R()*1040,y=R()*1880,e=h(L,`position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;background:${wd.acc};opacity:${.25+R()*.5};border-radius:${R()<.3?'50%':'4px'}`);
      const dx=(R()-.5)*120,dy=-60-R()*160;A(e,[{transform:'translate(0,0) rotate(0deg)'},{transform:`translate(${dx}px,${dy}px) rotate(${(R()-.5)*180}deg)`}],{s:t0,d,e:'linear'})}
  }else if(th.bgfx=='spot'){
    h(L,`position:absolute;inset:0;background:radial-gradient(60% 55% at 50% 38%,${world=='dark'?'rgba(43,232,127,.20)':'rgba(18,168,98,.10)'},transparent 72%)`);
    if(world=='dark'){const sp=h(L,'position:absolute;left:290px;top:-60px;width:500px;height:1500px;background:linear-gradient(180deg,rgba(120,255,180,.22),rgba(120,255,180,0));clip-path:polygon(38% 0,62% 0,100% 100%,0 100%)');A(sp,[{transform:'translateX(-24px)',opacity:.7},{transform:'translateX(24px)',opacity:1}],{s:t0,d,e:'ease-in-out'})}
    h(L,`position:absolute;inset:0;background-image:radial-gradient(${wd.line} 2px,transparent 2.5px);background-size:54px 54px;opacity:${world=='dark'?.5:.9}`);
    for(let i=0;i<14;i++){const s=10+R()*22,e=h(L,`position:absolute;left:${R()*1060}px;top:${R()*1900}px;width:${s}px;height:${s}px;background:${wd.acc};opacity:${.2+R()*.4}`);A(e,[{transform:'translateY(0)'},{transform:`translateY(${-80-R()*140}px)`}],{s:t0,d,e:'linear'})}
  }else if(th.bgfx=='stars'){
    if(world=='dark'){h(L,`position:absolute;inset:0;background:radial-gradient(90% 50% at 50% 100%,rgba(15,143,160,.35),transparent 70%),linear-gradient(180deg,#031024,#05224A 70%,#06304F)`);
      for(let i=0;i<46;i++){const s=2+R()*5,e=h(L,`position:absolute;left:${R()*1080}px;top:${R()*1920}px;width:${s}px;height:${s}px;border-radius:50%;background:#bff;opacity:${.25+R()*.6}`);A(e,[{transform:'translateY(0)'},{transform:`translateY(${-40-R()*100}px)`}],{s:t0,d,e:'linear'})}
      const ring=h(L,'position:absolute;left:-150px;right:-150px;top:1300px;height:900px;border-radius:50%;border:3px solid rgba(34,227,201,.25);box-shadow:0 0 120px rgba(34,227,201,.25) inset');A(ring,[{transform:'scale(1)'},{transform:'scale(1.06)'}],{s:t0,d,e:'ease-in-out'})}
    else{h(L,`position:absolute;inset:0;background:linear-gradient(180deg,#E8F8F6,#CFEDEA)`);for(let i=0;i<3;i++){const w=h(L,`position:absolute;left:-200px;right:-200px;top:${1300+i*120}px;height:700px;border-radius:50% 50% 0 0/120px 120px 0 0;background:rgba(13,182,160,${.10+i*.06})`);A(w,[{transform:'translateX(-40px)'},{transform:'translateX(40px)'}],{s:t0,d,e:'ease-in-out'})}}
  }else if(th.bgfx=='grid'){
    h(L,`position:absolute;inset:0;background:radial-gradient(80% 50% at 50% 0%,rgba(255,106,43,.10),transparent 70%),linear-gradient(180deg,#1F242D,#151921)`);
    h(L,`position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:72px 72px`);
    const gh=h(L,`position:absolute;left:-40px;top:60px;font:900 760px/1 Poppins;color:rgba(255,255,255,.045);letter-spacing:-.05em;white-space:nowrap`,String(seed%9+1).padStart(2,'0'));
    A(gh,[{transform:'translateX(0)'},{transform:'translateX(-60px)'}],{s:t0,d,e:'linear'});
    const floor=h(L,'position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.35))');
  }
  return L}

// --- transitions (cover -> swap at t0 -> reveal) ---
function transition(stage,th,newBg,t0,accent,seed){
  const ov=h(stage,'position:absolute;inset:0;z-index:45;pointer-events:none');const R=rng(seed*31+7);
  if(th.trans=='pixel'){const C=9,Rr=16,S=120;
    for(let r=0;r<Rr;r++)for(let c=0;c<C;c++){
      const dl=((C-1-c)*.012+(r)*.006)*(.7+R()*.6),q=h(ov,`position:absolute;left:${c*S}px;top:${r*S}px;width:${S+1}px;height:${S+1}px;background:${R()<.12?accent:newBg}`);
      A(q,[{transform:'scale(0)',opacity:1},{transform:'scale(1.02)',opacity:1}],{s:t0-.30+dl,d:.16,e:'ease-out'});
      const dl2=(R()*.20);A(q,[{opacity:1},{opacity:0}],{s:t0+.02+dl2,d:.16,e:'linear'});
      // hide before cover starts: opacity handled by scale(0)
    }
  }else if(th.trans=='wave'){
    const w=h(ov,`position:absolute;left:-120px;right:-120px;top:0;height:2500px;background:${newBg};border-radius:50%/200px;box-shadow:0 0 0 6px ${accent}55`);
    A(w,[{transform:'translateY(1960px)'},{transform:'translateY(-2540px)'}],{s:t0-.36,d:.72,e:'cubic-bezier(.5,0,.5,1)'});
  }else{ // slat
    const N=10,S=192;
    for(let i=0;i<N;i++){const q=h(ov,`position:absolute;left:0;top:${i*S}px;width:1080px;height:${S+1}px;background:${newBg};border-right:10px solid ${accent};transform:scaleX(0)`);
      const a0=t0-.30+i*.018,a1=t0+.02+i*.018+.24,D=a1-a0,m=(t0+.01+i*.018-a0)/D;
      A(q,[{transform:'scaleX(0)',transformOrigin:'0% 50%',offset:0},{transform:'scaleX(1)',transformOrigin:'0% 50%',offset:m*.98},{transform:'scaleX(1)',transformOrigin:'100% 50%',offset:m},{transform:'scaleX(0)',transformOrigin:'100% 50%',offset:1}],{s:a0,d:D,e:'cubic-bezier(.5,0,.4,1)'});}
  }
  // ensure hidden outside its animation window: elements start at scale(0)/offscreen via fill both
}

// --- captions ---
function norm(w){return w.toLowerCase().replace(/[^a-z0-9₹%'’]/g,'')}
function captions(layer,th,wd,words,wa,wb,heroList,t0,t1){
  const chunks=[];let cur=[];
  for(let i=wa;i<wb;i++){cur.push(i);const w=words[i].w,n=cur.length;
    if((n>=4&&/[.?!:;—–]$/.test(w))||n>=7||(n>=5&&/,$/.test(w))){chunks.push(cur);cur=[]}}
  if(cur.length){if(chunks.length&&cur.length<3)chunks[chunks.length-1]=chunks[chunks.length-1].concat(cur);else chunks.push(cur)}
  const hs=new Set((heroList||[]).map(norm));
  chunks.forEach((ch,ci)=>{
    const st=words[ch[0]].s-.04,en=ci+1<chunks.length?words[chunks[ci+1][0]].s-.03:t1;
    const box=h(layer,`position:absolute;left:60px;right:60px;top:${th.capPos}px;z-index:40;text-align:${th.capAlign};font:700 ${th.capSize}px/1.16 Poppins;letter-spacing:-.02em;color:var(--ink)`);
    {const a0=st-.01,a1=en+.02,D=a1-a0,o1=.02/D,o2=Math.max(o1+.001,(en-.04-a0)/D);
     A(box,[{opacity:0,offset:0},{opacity:1,offset:o1},{opacity:1,offset:o2},{opacity:0,offset:1}],{s:a0,d:D,e:'linear'});}
    ch.forEach((wi,k)=>{const W=words[wi],isH=hs.has(norm(W.w));
      let css='display:inline-block;white-space:pre;transform-origin:50% 70%;';
      let inner=W.w+(k<ch.length-1?' ':'');
      const sp=h(box,css,'');
      if(isH&&th.hero=='box'){sp.innerHTML='<span style="display:inline-block;padding:0 16px;margin:0 2px;border-radius:16px;background:rgba(34,227,201,.16);border:3px solid var(--acc);color:var(--acc);box-shadow:0 0 36px rgba(34,227,201,.4)">'+W.w+'</span>'+(k<ch.length-1?' ':'')}
      else if(isH){sp.style.color='var(--acc)';sp.style.fontWeight='800';sp.style.textShadow='0 0 0 transparent';sp.textContent=inner}
      else sp.textContent=inner;
      if(isH)A(sp,[{opacity:0,transform:'scale(2.1) translateY(10px)',filter:'blur(10px)'},{opacity:1,transform:'scale(1) translateY(0)',filter:'blur(0px)'}],{s:W.s-.06,d:.38,e:BACK});
      else A(sp,[{opacity:0,transform:'translateY(34px) scale(.85)'},{opacity:1,transform:'translateY(0) scale(1)'}],{s:W.s-.05,d:.24,e:BACK});
    });
  });
}

// --- stage build ---
function build(SPEC){
  const th=TH[SPEC.theme],stage=document.getElementById('stage');document.body.className=th.cls;
  const dur=SPEC.dur;
  const sc=SPEC.scenes;
  // header (persistent)
  const logo=h(stage,'','<img src="logo.png">');logo.className='logo';logo.style.zIndex=60;
  const tag=h(stage,'',SPEC.tag||'STUDY ABROAD');tag.className='tag';
  if(th.head=='strip'){tag.style.cssText+=';top:64px;right:44px;color:#8C94A3'}
  const layers=[];
  sc.forEach((s,i)=>{
    const wd=worldOf(th,s.world),L=h(stage,'');L.className='scene';L.style.background=wd.bg;L.style.zIndex=10+i;setVars(L,wd);
    const t0=s.t0,t1=s.t1;
    {const a0=t0-.001,a1=(i<sc.length-1)?t1+.012:t1+5,D=a1-a0;
     A(L,[{opacity:0,offset:0},{opacity:1,offset:.0001},{opacity:1,offset:i<sc.length-1?.9999:.9999},{opacity:i<sc.length-1?0:1,offset:1}],{s:a0,d:D,e:'linear'});}
    bgfx(L,th,wd,s.world,t0,t1,i+(SPEC.seed||0));
    captions(L,th,wd,SPEC.words,s.wa,s.wb,s.hero,t0,t1);
    if(s.prop){const b=h(L,`position:absolute;left:40px;top:${th.cy-500}px;width:1000px;height:1000px;transform:scale(${th.sc})`);
      const f=h(b,'position:absolute;inset:0');A(f,[{transform:'translateY(0)'},{transform:'translateY(-14px)'},{transform:'translateY(0)'}],{s:t0,d:t1-t0,e:'ease-in-out'});
      P[s.prop.type](f,s.prop,t0+.22,t1,wd,th)}
    // tag color per scene
    if(i>0){transition(stage,th,wd.bg,t0,wd.acc,i+(SPEC.seed||0)*3);sfx(t0-.1,'whoosh')}
    else sfx(t0+.05,'card');
    sfx(t0+.25,'card');
    layers.push(L);
  });
  if(th.head=='strip'){ // progress track
    const tr=h(stage,'position:absolute;left:60px;right:60px;bottom:210px;height:10px;border-radius:5px;background:rgba(255,255,255,.12);z-index:55');
    const fl=h(tr,'position:absolute;left:0;top:0;bottom:0;border-radius:5px;background:var(--acc);width:0',null);fl.style.setProperty('--acc','#FF6A2B');
    A(fl,[{width:'0%'},{width:'100%'}],{s:0,d:dur,e:'linear'});
  }
  window.SPECDUR=dur;
}
