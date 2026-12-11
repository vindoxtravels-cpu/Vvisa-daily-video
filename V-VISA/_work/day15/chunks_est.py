# Day 15 caption chunks. SILENT BUILD: word times ESTIMATED (no voice yet).
# When a real voice exists, replace with alignment-based times (see _work/day14/chunks.py).
import json, os
CH=[
("Can you work part-time while studying abroad?","Can you *work part-time*|while studying abroad?",["polo_hmm","s10"]),
("Often, yes. But your visa sets the rules.","Often, yes. But your *visa sets the rules.*",["polo_yes","s02"]),
("Many student visas allow limited hours during term time, and more during official holidays.","Many student visas allow *limited hours*|in term time, *more* in official holidays.",["s09","s12","polo_idea"]),
("The exact limit depends on the country, and it can change.","The exact limit *depends on the country,*|and it *can change.*",["polo_confused","s14"]),
("Some countries also limit where you work.","Some countries also limit *where you work.*",["s22","think"]),
("In the USA, for example, students mostly work on campus unless they get special permission.","In the USA, students mostly work *on campus*|unless they get *special permission.*",["s19","polo_oh"]),
("Here's the big one: don't plan your budget around a job.","Here's the big one: *don't plan your budget*|*around a job.*",["s05","s06","s15","s07"]),
("For your visa, you usually need to show you can pay fees and living costs without part-time income.","For your visa, show you can pay *fees and living costs*|*without part-time income.*",["s13","s03","polo_hmph","polo_cool"]),
("And never cross the limit.","And *never cross the limit.*",["s21","angry","polo_argh"]),
("Working more hours than allowed can put your visa at risk and hurt future applications.","Working more than allowed can put your *visa at risk*|and hurt *future applications.*",["s16","s17","headache","polo_sad","sad","polo_sleeptime"]),
("So check your visa conditions, track your hours every week, and keep your payslips.","So *check your visa conditions,* track your hours|*every week,* and keep your *payslips.*",["s08","s11","polo_goodjob"]),
("Studies first, shifts second.","*Studies first,* shifts second.",["s01","thumbs"]),
("Part-time work is a great way to gain experience and cover some expenses.","Part-time work is a great way to|*gain experience* and cover *some expenses.*",["s04","polo_haha","s23"]),
("Just play by the rules.","Just *play by the rules.*",["polo_chillbro","s18"]),
("Want to know the work rules for your country? DM START to V Visa, or visit vvisa dot in.","Want the work rules for your country?|*DM START* or visit vvisa.in",["polo_you","s00","polo_please","s20"]),
]
SCENE_START={2,4,6,8,10,12,14}
t=0.0;out=[]
def wdur(w): return 0.9*(0.13+0.052*len(w.strip('*.,?!:'))+(0.18 if w[-1:] in ",:." else 0))
for i,(tts,d,av) in enumerate(CH):
    if i: t+=(1.3 if i==14 else 0.85) if i in SCENE_START else 0.45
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
