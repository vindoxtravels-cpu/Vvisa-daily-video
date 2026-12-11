// ---------- core: deterministic timeline via paused Web Animations ----------
const EASE='cubic-bezier(.22,.9,.28,1)',BACK='cubic-bezier(.34,1.56,.64,1)',INOUT='cubic-bezier(.65,0,.35,1)';
let ANIMS=[],TICKS=[],SFXLOG=[];
const sfx=(t,k)=>SFXLOG.push([+(+t).toFixed(2),k]);
function A(el,kf,o){o=o||{};const s=o.s||0,d=Math.max(o.d||.5,.001);
  const a=el.animate(kf,{duration:d*1000,easing:o.e||EASE,fill:'both'});a.pause();ANIMS.push([a,s,d]);return a}
function seek(t){for(let i=0;i<ANIMS.length;i++){const x=ANIMS[i];x[0].currentTime=Math.min(Math.max((t-x[1])*1000,0),x[2]*1000)}
  for(let i=0;i<TICKS.length;i++)TICKS[i](t)}
function h(p,css,html,tag){const e=document.createElement(tag||'div');if(css)e.style.cssText=css;if(html!=null)e.innerHTML=html;if(p)p.appendChild(e);return e}
function em(p,css,ch){return h(p,'font-family:"Noto Color Emoji",sans-serif;line-height:1;'+css,ch)}
function rng(seed){return function(){seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));
// entrances; `b` = base transform kept during animation
function pop(el,s,d,b){b=b||'';A(el,[{transform:b+' scale(.15)',opacity:0},{transform:b+' scale(1)',opacity:1}],{s,d:d||.45,e:BACK})}
function rise(el,s,d,dy,b){b=b||'';A(el,[{transform:b+` translateY(${dy||90}px)`,opacity:0},{transform:b+' translateY(0)',opacity:1}],{s,d:d||.5})}
function slideX(el,s,dx,d,b){b=b||'';A(el,[{transform:b+` translateX(${dx}px)`,opacity:0},{transform:b+' translateX(0)',opacity:1}],{s,d:d||.55})}
function fade(el,s,d){A(el,[{opacity:0},{opacity:1}],{s,d:d||.3,e:'linear'})}
function grow(el,prop,from,to,s,d,e){const a={},b={};a[prop]=from;b[prop]=to;A(el,[a,b],{s,d,e:e||EASE})}
function shake(el,s,d,b){b=b||'';const n=8,kf=[];for(let i=0;i<=n;i++){const x=i==n?0:(i%2?1:-1)*(16-i*1.8);kf.push({transform:b+` translateX(${x}px) rotate(${x/6}deg)`})}A(el,kf,{s,d:d||.5,e:'linear'})}
function stamp(el,s,rot,b){b=b||'';A(el,[{transform:b+` rotate(${rot-14}deg) scale(2.6)`,opacity:0},{transform:b+` rotate(${rot}deg) scale(1)`,opacity:1}],{s,d:.32,e:'cubic-bezier(.2,1.4,.4,1)'})}
function typeText(el,text,s,d,caret){TICKS.push(t=>{const p=clamp((t-s)/d,0,1);const n=Math.floor(text.length*p);el.textContent=text.slice(0,n)+(caret&&p<1&&Math.floor(t*4)%2==0?'|':'')})}
function countUp(el,from,to,s,d,fmt){fmt=fmt||(v=>Math.round(v));TICKS.push(t=>{const p=clamp((t-s)/d,0,1),q=1-Math.pow(1-p,3);el.textContent=fmt(from+(to-from)*q)})}
