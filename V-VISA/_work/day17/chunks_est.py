# Day 17 caption chunks. SILENT BUILD: word times ESTIMATED (no voice yet).
import json, os
CH=[
("Planning to study abroad next year?","Planning to *study abroad*|*next year?*",["polo_hmm","s10"]),
("Here's a simple twelve-month timeline, so nothing sneaks up on you.","Here's a simple *12-month timeline,*|so *nothing sneaks up* on you.",["polo_idea","s02","s08"]),
("Twelve to ten months before: shortlist countries, courses and universities.","*12 to 10 months* before: shortlist|countries, courses and universities.",["s22","think","s09"]),
("Check entry requirements and the total cost.","Check *entry requirements*|and the *total cost.*",["polo_confused","s14"]),
("Ten to eight months: book your English test if you need one, and start your SOP, references and documents.","*10 to 8 months:* book your English test|if you need one, and start your|*SOP, references and documents.*",["s12","s19","polo_cool","s13"]),
("Eight to six months: apply to universities before their deadlines.","*8 to 6 months:* apply to universities|*before their deadlines.*",["s03","s16"]),
("Look for scholarships at the same time, because many close early.","Look for *scholarships* at the same time,|because many *close early.*",["polo_oh","s06","s15"]),
("Six to four months: accept your offer, pay any deposit, and get your funds and loan documents ready.","*6 to 4 months:* accept your offer, pay any|deposit, get your *funds and loan documents* ready.",["s04","polo_yes","s11"]),
("Four to two months: apply for your visa as soon as you're allowed.","*4 to 2 months:* apply for your *visa*|*as soon as you're allowed.*",["s07","polo_you"]),
("Processing times vary, so don't leave it to the last minute.","*Processing times vary,* so don't|leave it to the *last minute.*",["headache","polo_argh","s17","angry","s21"]),
("In the final month: book flights and accommodation, arrange insurance if needed, and carry copies of every document.","*Final month:* book *flights and accommodation,*|arrange insurance if needed, and carry|*copies of every document.*",["s01","polo_goodjob","s05","thumbs"]),
("Every country and intake is different, so always check the official dates.","Every country and intake is different,|so always *check the official dates.*",["polo_sad","sad","polo_hmph","polo_sleeptime","s18"]),
("Want your own month-by-month plan? DM START to V Visa, or visit vvisa dot in.","Want your own *month-by-month plan?*|*DM START* or visit vvisa.in",["polo_haha","s23","polo_chillbro","polo_please","s00","s20"]),
]
SCENE_START={2,4,5,7,8,10,11,12}
t=0.0;out=[]
def wdur(w): return 0.9*(0.13+0.052*len(w.strip('*.,?!:'))+(0.18 if w[-1:] in ",:.?" else 0))
for i,(tts,d,av) in enumerate(CH):
    if i: t+=(1.3 if i==12 else 0.85) if i in SCENE_START else 0.45
    disp=d.replace('|',' ').split()
    spoken=tts.split();tot=sum(wdur(w) for w in spoken)
    dt=sum(wdur(w) for w in disp);wt=[];x=t
    for w in disp: wt.append(round(x,3));x+=wdur(w)*tot/dt
    ks=t;ke=t+tot;t=ke
    out.append(dict(text=d,ks=round(ks,3),ke=round(ke,3),wt=wt,av=av))
    print(i,round(ks,2),round(ke,2),len(disp),d)
open('words.js','w').write('window.CH='+json.dumps(out)+';')
used=[a for c in CH for a in c[2]]
allav=sorted(f[:-4] for f in os.listdir('av'))
print('vo end',round(t,2),'avatars used',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
print('words',sum(len(c[0].split()) for c in CH))
