# Day 23 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("A guaranteed visa. A secret shortcut. Pay today or lose your seat! Sounds great? It's usually a scam.","*A guaranteed visa.* A secret shortcut.|Pay today or lose your seat!|Sounds great? It's usually|*a scam.*",["s07","polo_oh","s03","polo_hmm","s19"]),
("Here are four red flags to spot fake agents, before they take your money.","Here are *four red flags* to spot|*fake agents,* before they|take your money.",["s06","polo_idea","s22","s14"]),
("Red flag one: a guarantee. No agent can guarantee a visa. Only the embassy or immigration officers decide.","*Red flag one: a guarantee.*|No agent can guarantee a visa.|Only the *embassy or immigration|officers decide.*",["polo_argh","s15","polo_hmph","angry"]),
("Red flag two: fake documents. A fake bank statement or a bought offer letter can get you refused, and in some countries, banned for years.","*Red flag two: fake documents.*|A fake bank statement or a bought|offer letter can get you *refused,*|and in some countries, *banned for years.*",["s13","headache","polo_sad","sad","s16"]),
("Red flag three: money to the wrong place. Official visa fees are paid on the official website or visa centre, with a receipt. Never into a personal account.","*Red flag three: money to the|wrong place.* Official visa fees are paid|on the *official website* or visa centre,|with a receipt. Never into a *personal account.*",["s12","polo_confused","s21","s05","polo_cool"]),
("Red flag four: pressure. Only two seats left, pay today! Real deadlines are in your offer letter, and visa offices don't email from free Gmail accounts.","*Red flag four: pressure.* Only two|seats left, pay today! *Real deadlines*|are in your offer letter, and visa offices|don't email from *free Gmail accounts.*",["s10","polo_sleeptime","s17","think","s02","polo_chillbro"]),
("Before you pay anyone: confirm your offer directly with the university, check it lists the agent as a partner, and read the fees on the official visa website.","Before you pay anyone: *confirm your offer*|directly with the university, check it|lists the agent as a *partner,* and read the|fees on the *official visa website.*",["s09","s18","polo_goodjob","thumbs","polo_yes"]),
("Remember, you're responsible for everything in your application, even if someone else fills it in.","Remember, *you're responsible* for|everything in your application,|*even if someone else fills it in.*",["s20","polo_you","s11"]),
("Want honest, step by step help? DM START to V Visa, or visit vvisa dot in.","Want *honest, step-by-step* help?|*DM START* to V-Visa|or visit *vvisa.in*",["polo_please","s00","s04","s23","polo_haha","s01","s08"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH: print(len(t.split()),len(d.replace('|',' ').split()), [len(x) for x in d.replace('*','').split('|')])
