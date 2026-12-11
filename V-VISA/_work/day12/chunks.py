import json
SP=1.07
A=json.load(open('align.json'));C=A['characters'];S=A['character_start_times_seconds'];E=A['character_end_times_seconds']
tts=''.join(C)
# (tts substring, display text with *hero* and | linebreak, avatars)
CH=[
("Got your US admit? Amazing!","Got your *US admit?* Amazing!",["s04","polo_yes","s23"]),
("But your admit is not your visa.","But your admit is *not your visa.*",["s07","polo_oh"]),
("For America, you need an F-1 student visa.","For America, you need|an *F-1 student visa.*",["s02","s20"]),
("Here are the basics.","Here are the *basics.*",["s00","polo_cool"]),
("Step one: your I-20.","*Step one:* your I-20.",["s09"]),
("Your university must be SEVP-approved.","Your university must be|*SEVP-approved.*",["s22","s10"]),
("After you accept the offer and show your funds, it sends you a form called the I-20.","Accept the offer, show your funds,|and it sends you a form: the *I-20.*",["s12","s21","polo_goodjob"]),
("Check every detail on it: your name, your course, your dates.","Check *every detail:* your name,|your course, your dates.",["polo_hmm","s18","think"]),
("Step two: the SEVIS fee and the DS-160.","*Step two:* the SEVIS fee|and the DS-160.",["polo_idea"]),
("Pay the SEVIS I-901 fee online and keep the receipt.","Pay the *SEVIS I-901 fee* online|and keep the receipt.",["s16","polo_chillbro"]),
("Then fill the DS-160 visa form carefully.","Then fill the *DS-160* visa form|carefully.",["s14","s03"]),
("Your answers must match your documents.","Your answers must *match*|your documents.",["s19","thumbs"]),
("Step three: the visa interview.","*Step three:* the visa interview.",["s06"]),
("Book your slot early, because dates can fill fast in peak season.","Book your slot *early*, dates can|fill fast in peak season.",["s17","headache","s13"]),
("The officer wants to know three things:","The officer wants to know|*three things:*",["polo_confused","s05"]),
("why this course, how you will pay for it, and what your plans are after you study.","*Why this course,* how you'll pay,|and your *plans after study.*",["polo_please","s11"]),
("Answer simply and honestly, in your own words.","Answer *simply* and *honestly,*|in your own words.",["polo_haha","s08"]),
("No memorised speeches.","No *memorised speeches.*",["angry","polo_argh","sad","polo_sad"]),
("Rules and fees can change, so always check the official US visa website.","Rules and fees can change, so check|the *official US visa website.*",["polo_hmph","s15","polo_sleeptime"]),
("Planning for the US? DM START to V Visa, or visit vvisa dot in.","Planning for the US?|*DM START* or visit vvisa.in",["polo_you","s01"]),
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
