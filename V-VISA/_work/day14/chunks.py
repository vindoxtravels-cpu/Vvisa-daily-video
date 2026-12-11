import json
SP=1.07
A=json.load(open('align.json'));C=A['characters'];S=A['character_start_times_seconds'];E=A['character_end_times_seconds']
tts=''.join(C)
# (tts substring, display text with *hero* and | linebreak, avatars)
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
pos=0;out=[]
for t,d,av in CH:
    i=tts.index(t,pos);j=i+len(t)-1;pos=j+1
    ks=S[i]/SP;ke=E[j]/SP
    # word times: display words proportional to tts char offsets
    words=d.replace('|',' | ').split()
    disp=[w for w in words if w!='|']
    n=len(disp);wt=[]
    for k in range(n):
        ci=i+int(round(k/n*len(t)))
        while ci<j and tts[ci]==' ': ci+=1
        wt.append(round(S[ci]/SP,3))
    out.append(dict(text=d,ks=round(ks,3),ke=round(ke,3),wt=wt,av=av))
    print(round(ks,2),round(ke,2),d)
json.dump(out,open('chunks.json','w'))
open('words.js','w').write('window.CH='+json.dumps(out)+';')
print('vo end',E[-1]/SP)
