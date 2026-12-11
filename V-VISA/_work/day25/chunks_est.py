# Day 25 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("You just landed abroad. Congrats! But your first week has a few must-dos that many students miss.","You just *landed abroad.* Congrats!|But your *first week* has a few|*must-dos* that many students miss.",["s00","polo_yes","s04","s07","polo_sad"]),
("Here's your arrival week checklist, in four parts.","Here's your *arrival-week checklist,*|in *four parts.*",["s21","polo_idea","s09"]),
("One: your visa status. Check that your entry stamp or e-visa is correct, and collect your residence card if your country needs one.","*One: your visa status.* Check that|your *entry stamp or e-visa* is correct,|and *collect your residence card*|if your country needs one.",["s22","polo_hmm","think","s10","s18"]),
("Two: register. Finish your university enrolment, and register your address with the local office where required.","*Two: register.* Finish your|*university enrolment,* and register|your *address* with the local office|where required.",["s12","polo_confused","s14","s02"]),
("In Germany, for example, it's usually within two weeks.","In Germany, for example,|it's usually *within two weeks.*",["polo_oh","s16","s01"]),
("Three: money and phone. Get a local SIM, open a student bank account, and track your spending from day one.","*Three: money and phone.* Get a|*local SIM,* open a *student bank account,*|and *track your spending* from day one.",["polo_cool","s08","thumbs","polo_goodjob"]),
("Four: health and safety. Register with a local doctor where you can, and save the emergency numbers.","*Four: health and safety.* Register|with a *local doctor* where you can,|and save the *emergency numbers.*",["s11","polo_chillbro","s03"]),
("Keep copies of your passport and visa, separate from the originals.","Keep *copies* of your passport and visa,|*separate from the originals.*",["s05","sad","polo_hmph","s19"]),
("Also, read your visa conditions again: work hours, attendance, and reporting a new address.","Also, read your *visa conditions* again:|*work hours, attendance,* and|reporting a *new address.*",["s13","headache","polo_argh","angry","s15","s17"]),
("Every country has its own steps, so follow your university's international office and the official websites.","Every country has its *own steps,* so|follow your university's *international|office* and the *official websites.*",["s06","polo_sleeptime","s20"]),
("Just landed, or flying soon? DM START to V Visa, or visit vvisa dot in.","*Just landed,* or flying soon?|*DM START* to V-Visa|or visit *vvisa.in*",["polo_please","polo_you","s23","polo_haha"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH: print(len(t.split()),len(d.replace('|',' ').split()), [len(x) for x in d.replace('*','').split('|')])
