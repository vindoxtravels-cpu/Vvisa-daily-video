# Day 24 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("Your visa got refused. It hurts. But a refusal is not the end. What you do next matters most.","Your visa got *refused.* It hurts.|But a refusal is *not the end.*|What you do next *matters most.*",["sad","polo_sad","s13","polo_chillbro","s09"]),
("Here are four steps to bounce back, the smart way.","Here are *four steps* to|*bounce back,* the smart way.",["s06","polo_idea","s04"]),
("Step one: read the refusal letter carefully. It shows why the officer said no. That's your fix-it list.","*Step one: read the refusal letter*|carefully. It shows *why* the officer|said no. That's your *fix-it list.*",["s22","polo_hmm","think","s21","s19"]),
("Step two: don't rush to reapply. The same documents usually get the same answer.","*Step two: don't rush to reapply.*|The same documents usually|get *the same answer.*",["s05","polo_hmph","s10","headache"]),
("Step three: fix each reason. Funds unclear? Show where the money came from. Weak study plan? Explain why this course fits your goals.","*Step three: fix each reason.*|Funds unclear? Show *where the money|came from.* Weak study plan? Explain|why this course *fits your goals.*",["s12","polo_confused","s18","polo_cool","s03","polo_goodjob"]),
("Step four: know your options. Some countries let you ask for a review if there was a mistake. Often, a stronger new application is faster.","*Step four: know your options.*|Some countries let you ask for a *review*|if there was a mistake. Often, a *stronger|new application* is faster.",["s14","polo_oh","s07","s02","thumbs"]),
("And always declare a past refusal on future forms. Hiding it can be treated as lying, which is far worse.","And *always declare a past refusal*|on future forms. Hiding it can be|*treated as lying,* which is far worse.",["s20","s15","angry","polo_argh","s17"]),
("Rules and time limits differ by country, so always check the official visa website.","Rules and time limits *differ by country,*|so always check the|*official visa website.*",["s16","polo_sleeptime","s11","polo_you"]),
("Got a refusal letter? DM START to V Visa, or visit vvisa dot in.","Got a *refusal letter?*|*DM START* to V-Visa|or visit *vvisa.in*",["polo_please","s00","polo_yes","s23","polo_haha","s01","s08"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH: print(len(t.split()),len(d.replace('|',' ').split()), [len(x) for x in d.replace('*','').split('|')])
