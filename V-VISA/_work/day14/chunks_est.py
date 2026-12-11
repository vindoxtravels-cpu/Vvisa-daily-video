# Day 14 caption chunks. SILENT BUILD: word times ESTIMATED (no voice yet).
# When a real voice exists, replace with alignment-based times (see _work/day13/chunks.py).
import json
CH=[
("Scholarship or education loan?","Scholarship or *education loan?*",["polo_hmm","s10"]),
("Both can pay for studying abroad, but they work very differently.","Both can pay for studying abroad,|but they work *very differently.*",["s20","polo_confused"]),
("Let's start with scholarships.","Let's start with *scholarships.*",["s00","polo_haha"]),
("A scholarship is money you don't pay back.","A scholarship is money you|*don't pay back.*",["s04","polo_yes"]),
("It can come from your university, a government or a private group.","It can come from your *university,*|a *government* or a private group.",["s09","s22"]),
("Some reward marks, some need, and many cover only part of the fees.","Some reward *marks,* some *need,*|and many cover *only part* of the fees.",["s14","think"]),
("The catch? Seats are limited and deadlines come early.","The catch? Seats are *limited*|and deadlines come *early.*",["s07","polo_oh","headache"]),
("So start looking months before you apply.","So start looking *months before* you apply.",["s08","polo_idea"]),
("An education loan is money you borrow and repay with interest.","An *education loan* is money you|borrow and *repay with interest.*",["s13","polo_hmph"]),
("Banks usually need a co-applicant, like a parent.","Banks usually need a *co-applicant,*|like a parent.",["s12","s16","s05"]),
("Bigger loans may need collateral.","Bigger loans may need *collateral.*",["s15","angry","s06"]),
("Many loans let you repay after your course, but interest can still grow while you study.","Many loans let you repay *after your course,*|but *interest can still grow* while you study.",["s11","polo_sleeptime","sad"]),
("The smart plan: scholarships first, then borrow only the gap.","The smart plan: scholarships first,|then *borrow only the gap.*",["polo_cool","s02","thumbs"]),
("Keep your scholarship and loan sanction letters ready for your proof of funds.","Keep your scholarship and *loan sanction letters*|ready for your *proof of funds.*",["s19","s21","polo_goodjob"]),
("Rates and rules differ, so compare banks and check the official rules.","Rates and rules differ, so *compare banks*|and check the *official rules.*",["s03","polo_argh","polo_sad","s17"]),
("Need help planning your funds? DM START to V Visa, or visit vvisa dot in.","Need help planning your funds?|*DM START* or visit vvisa.in",["polo_you","s01","polo_please","s18","s23","polo_chillbro"]),
]
SCENE_START={3,6,8,11,12,14,15}  # longer pause before these chunks
t=0.0;out=[]
def wdur(w): return 0.9*(0.13+0.052*len(w.strip('*.,?!:'))+(0.18 if w[-1:] in ",:" else 0))
for i,(tts,d,av) in enumerate(CH):
    if i: t+=(1.4 if i==15 else 0.85) if i in SCENE_START else 0.5
    disp=[w for w in d.replace('|',' ').split()]
    # spread display words over the duration of the spoken words
    spoken=tts.split();tot=sum(wdur(w) for w in spoken)
    dt=sum(wdur(w) for w in disp);wt=[];x=t
    for w in disp: wt.append(round(x,3));x+=wdur(w)*tot/dt
    ks=t;ke=t+tot;t=ke
    out.append(dict(text=d,ks=round(ks,3),ke=round(ke,3),wt=wt,av=av))
    print(round(ks,2),round(ke,2),d)
open('words.js','w').write('window.CH='+json.dumps(out)+';')
used=[a for c in CH for a in c[2]];import os
allav=sorted(f[:-4] for f in os.listdir('av'))
print('vo end',t,'avatars used',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used))
print('words',sum(len(c[0].split()) for c in CH))
