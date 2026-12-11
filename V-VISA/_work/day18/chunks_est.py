# Day 18 caption chunks. SILENT BUILD: word times ESTIMATED (no voice yet).
import json, os
CH=[
("One missing document can delay your whole visa.","*One missing document*|can *delay your whole visa.*",["s07","polo_oh","headache"]),
("So here's the checklist most students need, in four groups.","So here's the *checklist* most students need,|in *four groups.*",["s21","polo_idea","s02"]),
("One: identity. A passport valid for long enough, and photos in the exact size asked.","*One: identity.* A passport valid for long enough,|and photos in the *exact size asked.*",["s22","polo_cool","s18"]),
("Two: study proof. Your offer or admission letter, plus transcripts, degree certificates, and English test results if required.","*Two: study proof.* Your *offer or admission letter,*|plus transcripts, degree certificates,|and English test results if required.",["s12","think","s09","polo_hmm"]),
("Three: money. Bank statements, loan sanction letters or sponsor letters that clearly show you can pay fees and living costs.","*Three: money.* Bank statements, loan sanction|letters or sponsor letters that clearly show|you can pay *fees and living costs.*",["s04","polo_goodjob","thumbs","s11"]),
("Four: extras. Your SOP or study plan, the visa fee receipt, and health insurance or medical tests where required.","*Four: extras.* Your SOP or study plan,|the *visa fee receipt,* and health insurance|or medical tests *where required.*",["s10","polo_confused","s14","s05"]),
("Now, the part people miss.","Now, the *part people miss.*",["s03","polo_hmph"]),
("Your name, date of birth and dates must match on every single document.","Your *name, date of birth and dates*|must *match on every single document.*",["s19","polo_argh","angry","s15"]),
("Documents not in English may need certified translations.","Documents not in English may need|*certified translations.*",["s16","polo_sleeptime","s17"]),
("And keep originals plus copies, in the order your checklist lists them.","Keep *originals plus copies,* in the|*order your checklist lists them.*",["s01","polo_yes","s08"]),
("Every country has its own official checklist, so always start there.","Every country has its *own official checklist,*|so *always start there.*",["sad","polo_sad","s06","polo_chillbro","s13"]),
("Want us to check your documents before you apply? DM START to V Visa, or visit vvisa dot in.","Want us to *check your documents* before you apply?|*DM START* to V-Visa or visit *vvisa.in*",["polo_haha","s23","polo_please","polo_you","s00","s20"]),
]
SCENE_START={2,3,4,5,6,8,10,11}
t=0.0;out=[]
def wdur(w): return 0.9*(0.13+0.052*len(w.strip('*.,?!:'))+(0.18 if w[-1:] in ",:.?" else 0))
for i,(tts,d,av) in enumerate(CH):
    if i: t+=(1.3 if i==11 else 0.85) if i in SCENE_START else 0.45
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
