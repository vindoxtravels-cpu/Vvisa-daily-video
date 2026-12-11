import json,re,sys
U='/mnt/user-data/uploads/V-VISA/'
tpl=open(U+'_work/template/day5_template.html').read()
al=json.load(open(U+'Audio/day08_vo_alignment.json'))
W=[x for x in al['words'] if x.get('type','word')=='word']
chunks=[
("Got a German *admission* letter?",0,4,0),
("That's not *your visa* yet.",5,9,.1),
("The visa is a *separate* step.",10,15,.1),
("*Official* German websites|and embassy pages list exactly what's needed.",16,25,.2),
("Many students *celebrate* the admission,|then start the visa process late.",26,36,.1),
("Others send documents|that *don't match* each other.",37,44,.2),
("Both *slow* everything down.",45,48,.2),
("So remember *three steps.*",49,52,.2),
("*First:* your admission.|Keep your university letter ready,",53,60,.2),
("Check if your course is in *English or German,*|because language proof depends on it.",61,76,.2),
("*Second:* your funds.",77,79,.2),
("Germany asks you to show|you can *support* yourself,",80,88,.2),
("many students use a *blocked account.*",89,95,.2),
("The amount changes,|so check the *official website* for current numbers.",96,106,.2),
("*Third:* insurance and your appointment.",107,111,.2),
("Arrange *health cover,* then book|your embassy or consulate slot early.",112,122,.2),
("Don't just get *admitted.*",123,126,.1),
("Get *visa-ready.*",127,128,.2),
("Want a simple checklist?|*DM START* or visit vvisa.in",129,139,0)]
KS=[round(W[a]['start']-0.0,2) for _,a,b,_ in chunks]
KE=[round(min(W[b]['end'],W[b]['start']+1.2),2) for _,a,b,_ in chunks]
KE[-1]=round(W[139]['end'],2)
SPV=1.08
CH_JS='const CHUNKS=[\n'+',\n'.join(' ["%s",%s]'%(t.replace('"','\\"'),p) for t,a,b,p in chunks)+'];\n'
CH_JS+='const KS=%s,KE=%s,SP=%s;\n'%(json.dumps(KS),json.dumps(KE),SPV)

# ---- palette swap ----
head,rest=tpl.split('/* ---------- script / captions ---------- */')
pal=[('linear-gradient(180deg,#8CF2D0,#14B87F 55%,#0E6BA8)','linear-gradient(180deg,#F6D49A,#C8742C 55%,#7A3E10)'),
('#0A2E36','#0F2A1F'),('#0B3A44','#17402C'),('#F3F7F4','#F6EEDF'),('#E6F4EE','#EFE2CB'),('#0B2A33','#10281D'),('#3EE6B0','#8FD1A8'),('#FF6B5E','#D9542B'),('#FFC24A','#EBB54A'),('#D98200','#B5651D'),('#123F49','#1D4A33'),('#9FE8CF','#BFE3C9'),('#BFD8D6','#CFE0CF'),('#E1EAE6','#E8DEC8'),('#DCE6E2','#E3D8BF'),('#14B87F','#3E9A64'),
('rgba(62,230,176','rgba(143,209,168'),('rgba(11,42,51','rgba(16,40,29'),('rgba(4,30,36','rgba(8,24,16'),('rgba(2,16,20','rgba(4,14,8'),('rgba(128,160,160','rgba(160,150,120'),('rgba(255,194,74','rgba(235,181,74')]
def P(s):
    for a,b in pal: s=s.replace(a,b)
    return s
head=P(head)

head=head.replace('<title>Sample Day 5</title>','<title>Day 8</title>')
# split rest: take helper section from '/* ===== 0 Opener' scene (inclusive) to '/* ===== 1 Hook'
helpers_start=rest.index('/* ---------- avatars ---------- */')
helpers=rest[helpers_start:rest.index('/* ===== 1 Hook')]
helpers=P(helpers)
# avatar block replace
av_new='''/* ---------- avatars ---------- */
const AVF=['polo_hmm','polo_cool','polo_argh','polo_confused','polo_oh','polo_idea','polo_chillbro','polo_goodjob','polo_yes','polo_you','polo_please'];
const AVI={};const avBox=document.getElementById('av');
AVF.forEach(f=>{const i=document.createElement('img');i.src='av/'+f+'.png';avBox.appendChild(i);AVI[f]=i});
const AVT=[[0,null],[CS[0]+.1,'polo_hmm'],[CS[2],'polo_cool'],[CS[4],'polo_argh'],[CS[5],'polo_confused'],[CS[7],'polo_oh'],[CS[8],'polo_idea'],[CS[10],'polo_chillbro'],[CS[13],'polo_hmm'],[CS[14],'polo_goodjob'],[CS[16],'polo_yes'],[CS[18],'polo_you']];
'''
a=helpers.index('/* ---------- avatars ---------- */');b=helpers.index('function updAv')
helpers=helpers[:a]+av_new+helpers[b:]
# bg wipe: replace drawBg
bg_new='''function drawBg(t){const k=worldAt(t);const cur=PLAN[k],prev=PLAN[Math.max(0,k-1)];const ts=cur[0];
 for(let y=0;y<NY;y++)for(let x=0;x<NX;x++){
  const d=(x/NX)*.36+((y%2)?.05:0)+hash(x,y,k)*.02;const on=k===0||t>=ts+d;
  const base=on?cur[3]:prev[3];const dark=(on?cur[2]:prev[2])!=='L';
  const n=(hash(x,y,99)-.5)*(dark?7:5);
  let col=shade(base,n);
  if(on&&t<ts+d+.12&&k>0)col=dark?'#E39A4F':'#E9B97E';
  if(on&&t<ts+d+.12&&k>0&&cur[2]==='B')col='#8ED6FF';
  ctx.fillStyle=col;ctx.fillRect(x*CELL,y*CELL,CELL,CELL)}}

'''
# plan
plan0='''/* ---------- scenes plan ---------- */
const PLAN=[
 [0,CS[0]-.0,'L','#F6EEDF'],
 [CS[0],CS[2],'D','#0F2A1F'],
 [CS[2],CS[4],'L','#F6EEDF'],
 [CS[4],CS[7],'D','#17402C'],
 [CS[7],CS[8],'L','#EFE2CB'],
 [CS[8],CS[10],'D','#0F2A1F'],
 [CS[10],CS[13],'L','#F6EEDF'],
 [CS[13],CS[14],'D','#17402C'],
 [CS[14],CS[16],'L','#EFE2CB'],
 [CS[16],CS[18],'D','#0F2A1F'],
 [CS[18],DUR,'B','#0E6BA8']];
const WCOL={L:'#F6EEDF',D:'#0F2A1F',B:'#0E6BA8'};
function worldAt(t){let k=0;PLAN.forEach((p,i)=>{if(t>=p[0])k=i});return k}

/* ---------- pixel background ---------- */
const bgc=document.getElementById('bgc'),ctx=bgc.getContext('2d');const CELL=40,NX=27,NY=48;
function shade(hex,k){const h=hex.replace('#','');const r=parseInt(h.substr(0,2),16),g=parseInt(h.substr(2,2),16),b=parseInt(h.substr(4,2),16);const f=v=>Math.max(0,Math.min(255,Math.round(v+k)));return `rgb(${f(r)},${f(g)},${f(b)})`}
'''
plan=plan0+bg_new
# captions + registry from helpers: helpers currently begins with avatars; need drawBg after plan -> fine since function hoisting (shade/ctx defined before call)
scenes=open('/tmp/claude-0/-home-claude-virtualvisa-ai-reel-videos/234efc91-a50b-5a60-af79-790f4f563c6f/scratchpad/d8/scenes.js').read()
# opener scene from template (palette swapped)
op_a=rest.index('/* ===== 0 Opener');op_b=rest.index('/* ===== 1 Hook')
opener=P(rest[op_a:op_b]).replace('for(let i=1;i<=5;i++)','for(let i=1;i<=8;i++)').replace('-r*4*420','-r*7*420')
# stepBar helpers from template
sb_a=rest.index('function stepBar');sb_b=rest.index('scene(5,')
stepb=P(rest[sb_a:sb_b])
tail_a=rest.index('/* ---------- master seek ---------- */')
tail=P(rest[tail_a:])
# remove from helpers the pre-scene opener content (helpers ends right before Hook so contains opener) -> cut opener out
o=helpers.index('/* ===== 0 Opener')
helpers=helpers[:o]
mid='''const R=2.8;
'''+CH_JS+'''const CS=KS.map(x=>VO+x/SP),CE=KE.map(x=>VO+x/SP);
const DUR=Math.ceil((CE[CE.length-1]+1.2)*10)/10;
window.DUR=DUR;window.CS=CS;
'''
html=head+mid+plan+helpers+opener+stepb+scenes+tail
open('/tmp/claude-0/-home-claude-virtualvisa-ai-reel-videos/234efc91-a50b-5a60-af79-790f4f563c6f/scratchpad/d8/index.html','w').write(html)
cs=[3+k/SPV for k in KS]; ce=[3+k/SPV for k in KE]
dur=round((int((ce[-1]+1.2)*10+.9999))/10,1)
json.dump({'KS':KS,'KE':KE,'CS':cs,'CE':ce,'DUR':dur},open('/tmp/claude-0/-home-claude-virtualvisa-ai-reel-videos/234efc91-a50b-5a60-af79-790f4f563c6f/scratchpad/d8/timing.json','w'))
print(KS,KE,dur)
