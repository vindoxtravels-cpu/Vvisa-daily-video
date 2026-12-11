# Day 21 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("Your tuition is planned. But have you budgeted for living abroad? Rent, food and bus passes add up fast.","Your *tuition is planned.* But have you|budgeted for *living abroad?* Rent, food|and bus passes *add up fast.*",["s07","polo_hmm","s13","polo_oh","s14"]),
("Let's build a simple monthly budget, in four steps.","Let's build a *simple monthly budget,*|in *four steps.*",["s08","polo_idea","s00"]),
("Step one: rent. It's usually your biggest cost. Compare university housing with shared flats, and check if bills are included.","*Step one: rent.* It's usually your|*biggest cost.* Compare university|housing with shared flats, and check|if *bills are included.*",["s22","polo_confused","s10","think","s18"]),
("Step two: daily needs. Food, travel, phone and internet. Cooking at home and using student travel passes can save a lot.","*Step two: daily needs.* Food, travel,|phone and internet. *Cooking at home*|and using *student travel passes*|can save a lot.",["s05","polo_haha","s21","polo_cool","s16"]),
("Step three: one-time costs. Deposits, warm clothes, books, and health insurance where required. Plan these before you fly.","*Step three: one-time costs.* Deposits,|warm clothes, books, and *health insurance*|where required. *Plan these before you fly.*",["s12","headache","polo_sleeptime","s09","s02"]),
("Step four: a safety buffer. Keep some money aside for emergencies, and remember, exchange rates can change.","*Step four: a safety buffer.* Keep some|money aside for *emergencies,* and remember,|*exchange rates can change.*",["s06","polo_sad","s11","s15"]),
("Also, many countries ask you to show living costs in your proof of funds. The amount differs by country and city, so check the official visa website.","Also, many countries ask you to show|*living costs in your proof of funds.*|The amount *differs by country and city,*|so check the *official visa website.*",["s03","polo_argh","angry","s17","sad"]),
("Don't plan to pay everything from part-time work. Treat it as a bonus, not your budget.","Don't plan to pay everything from|*part-time work.* Treat it as a *bonus,*|*not your budget.*",["polo_hmph","s19","thumbs","polo_chillbro","polo_goodjob"]),
("Want help planning your study abroad budget? DM START to V Visa, or visit vvisa dot in.","Want help planning your|study abroad budget? *DM START* to|V-Visa or visit *vvisa.in*",["polo_please","s20","polo_you","s01","s04","polo_yes","s23"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH: print(len(t.split()),len(d.replace('|',' ').split()))
