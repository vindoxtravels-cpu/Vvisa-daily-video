# Day 19 caption chunks. SILENT BUILD: word times ESTIMATED (no voice yet).
# (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("Five study visa myths that trip up students. Let's bust them.","*Five study visa myths*|that trip up students.|Let's *bust them.*",["s07","polo_oh","s21"]),
("Myth one: an agent can guarantee your visa.","*Myth one:* an agent can|*guarantee your visa.*",["polo_hmm","s14"]),
("Truth: only the embassy or immigration office decides. Anyone promising a guarantee is a red flag.","*Truth:* only the *embassy or immigration*|*office decides.* Anyone promising|a guarantee is a *red flag.*",["s15","polo_argh","s19"]),
("Myth two: more money in the bank means approval.","*Myth two:* more money in the|bank *means approval.*",["s22","polo_confused"]),
("Truth: your funds must be enough, and you must show where they came from. A sudden big deposit can raise questions.","*Truth:* your funds must be *enough,*|and you must *show where they came from.*|A *sudden big deposit* can raise questions.",["s09","polo_idea","think","s06"]),
("Myth three: a study gap means automatic rejection.","*Myth three:* a study gap means|*automatic rejection.*",["sad","polo_sad"]),
("Truth: gaps are common. Explain yours honestly, with proof like work letters or certificates.","*Truth:* gaps are common.|*Explain yours honestly,* with proof like|*work letters or certificates.*",["polo_chillbro","s11","thumbs"]),
("Myth four: one refusal ends your dream.","*Myth four:* one refusal|*ends your dream.*",["headache","s13","angry"]),
("Truth: you can usually reapply. Read the refusal letter, fix those exact points, then apply again.","*Truth:* you can usually *reapply.*|Read the refusal letter, *fix those*|*exact points,* then apply again.",["polo_goodjob","s10","s04"]),
("Myth five: a high English score is all you need.","*Myth five:* a high English score|is *all you need.*",["polo_hmph","s12"]),
("Truth: officers look at your whole profile: your course choice, your funds, your plans, and your documents.","*Truth:* officers look at your *whole profile:*|your *course choice,* your *funds,*|your *plans,* and your *documents.*",["s03","polo_cool","s16","s18"]),
("Rules differ by country, so always check the official website.","Rules *differ by country,* so always|check the *official website.*",["s08","polo_sleeptime","s17","s02"]),
("Heard a visa myth and not sure if it's true? DM START to V Visa, or visit vvisa dot in.","Heard a visa myth and not sure it's true?|*DM START* to V-Visa or visit *vvisa.in*",["polo_haha","s23","polo_please","polo_you","s00","polo_yes","s01","s20","s05"]),
]
SCENE_START={1,3,5,7,9,11,12}
if __name__=='__main__':
    t=0.0;out=[]
    def wdur(w): return 0.9*(0.13+0.052*len(w.strip('*.,?!:'))+(0.18 if w[-1:] in ",:.?" else 0))
    for i,(tts,d,av) in enumerate(CH):
        if i: t+=(1.3 if i==12 else 0.85) if i in SCENE_START else 0.5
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
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
