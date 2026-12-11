# Day 26 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
# SILENT build: word times are ESTIMATED (no voice). Re-time from a real alignment when voiced.
import json, os, re
CH=[
("Visa sorted, bags packed? Wait. There's one thing many students leave till the last minute: health insurance.",
 "Visa sorted, bags packed? *Wait.*|There's one thing many students|leave till the *last minute:*|*health insurance.*",["s00","s07","polo_hmm","s14"]),
("Here's student health insurance, made simple, in four checks.",
 "Here's *student health insurance,*|made simple, in *four checks.*",["s06","s21","polo_idea"]),
("One: is it a visa rule? Often, yes. Australia asks for O S H C, and Ireland asks for private medical insurance.",
 "*One: is it a visa rule?* Often, yes.|Australia asks for *OSHC,* and Ireland|asks for *private medical insurance.*",["s10","polo_confused","s22","think"]),
("The UK is different: you pay a health surcharge with your visa application, which lets you use the NHS.",
 "The *UK is different:* you pay a|*health surcharge* with your visa|application, which lets you *use the NHS.*",["s02","polo_cool","s09","s18"]),
("Two: public or private. Some countries use a public scheme, others need a private plan, and some universities add their own.",
 "*Two: public or private.* Some countries|use a *public scheme,* others need a|*private plan,* and some universities|add their own.",["s12","polo_chillbro","s03","s01"]),
("Three: read what it covers. Check hospital stays, doctor visits and emergencies, and whether dental or medicines cost extra.",
 "*Three: read what it covers.* Check|*hospital stays, doctor visits* and|*emergencies,* and whether dental|or medicines *cost extra.*",["s11","polo_oh","s16","thumbs"]),
("Four: no gaps. Your cover should start when you arrive and last your whole stay. A gap can put your visa at risk.",
 "*Four: no gaps.* Your cover should start|when you arrive and last your *whole stay.*|A *gap* can put your *visa at risk.*",["s13","polo_argh","angry","s15","headache"]),
("And travel insurance is often not enough for study visas.",
 "And *travel insurance* is often|*not enough* for study visas.",["polo_hmph","s19","sad","polo_sad"]),
("Keep your policy document and insurance card handy for your visa, enrolment and registration.",
 "Keep your *policy document* and|*insurance card* handy for your|*visa, enrolment and registration.*",["s05","polo_goodjob","s04","polo_yes"]),
("Rules and amounts differ by country and can change, so check the official visa website and your university.",
 "Rules and amounts *differ by country*|and can change, so check the|*official visa website* and your university.",["polo_sleeptime","s17","s08","s20"]),
("Not sure which cover you need? DM START to V Visa, or visit vvisa dot in.",
 "Not sure *which cover* you need?|*DM START* to V-Visa|or visit *vvisa.in*",["polo_please","polo_you","s23","polo_haha"]),
]
RATE=2.75  # words per second, like earlier silent builds
GAP=.42
def est():
    out=[];t=0.0
    for tts,disp,av in CH:
        ws=disp.replace('|',' ').replace('*','').split()
        wt=[];
        for w in ws:
            wt.append(round(t,3))
            d=(0.11+0.041*len(w))
            if re.search(r'[.?!]$',w): d+=.28
            elif re.search(r'[,:]$',w): d+=.12
            t+=d
        out.append({"text":disp,"ks":wt[0],"ke":round(t-.15,3),"wt":wt,"av":av})
        t+=GAP
    return out
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    tts=' '.join(c[0] for c in CH);print('words',len(tts.split()),'chars',len(tts))
    o=est();open('words.js','w').write('window.CH='+json.dumps(o)+';\n');print('voice end',o[-1]['ke'])
    for t,d,a in CH: print(len(d.replace('|',' ').split()), [len(x) for x in d.replace('*','').split('|')])
