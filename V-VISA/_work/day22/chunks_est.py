# Day 22 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("Top ranked university, or the right university for you? Rankings look impressive, but they don't tell the whole story.","*Top ranked university,* or the|*right university for you?* Rankings|look impressive, but they don't|tell the *whole story.*",["s07","polo_hmm","s09","polo_oh","s13"]),
("Most big rankings lean heavily on research and reputation. Your classes, your fees and your future job are a different question.","Most big rankings lean heavily on|*research and reputation.* Your classes,|your fees and your future job|are a *different question.*",["s10","think","polo_confused","s03"]),
("So before you apply, check the fit in four steps.","So before you apply,|check the *fit in four steps.*",["s08","polo_idea","s00"]),
("Step one: the course. Read the modules, not just the course name. Does it match the career you want?","*Step one: the course.* Read the|*modules,* not just the course name.|Does it *match the career you want?*",["s22","s18","polo_hmph","s02","polo_cool"]),
("Step two: the total cost. Add up tuition and living costs, then subtract any scholarship. A cheaper city can make a big difference.","*Step two: the total cost.* Add up|tuition and living costs, then subtract|any scholarship. A *cheaper city* can|make a *big difference.*",["s12","headache","s14","polo_haha","s21"]),
("Step three: outcomes. Look for internships, work placements, industry links, and where graduates actually work.","*Step three: outcomes.* Look for|*internships, work placements,*|industry links, and *where|graduates actually work.*",["s05","s16","polo_sleeptime","s06","polo_yes"]),
("Step four: visa basics. Make sure the university is approved for international student visas, and that you meet its entry requirements.","*Step four: visa basics.* Make sure the|university is *approved for international|student visas,* and that you meet|its *entry requirements.*",["s15","polo_argh","angry","s17","sad"]),
("Use rankings as a starting point, not the final answer. The best university is the one that fits your goals, your budget and your profile.","Use rankings as a *starting point,*|not the final answer. The *best university*|is the one that fits *your goals,|your budget and your profile.*",["s11","polo_sad","s19","thumbs","polo_chillbro","polo_goodjob"]),
("Want help building a shortlist that fits you? DM START to V Visa, or visit vvisa dot in.","Want help building a *shortlist*|that fits you? *DM START* to|V-Visa or visit *vvisa.in*",["polo_please","s20","polo_you","s01","s04","s23"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH: print(len(t.split()),len(d.replace('|',' ').split()))
