# Day 16 caption chunks (tts text, display text with *hero* and | line breaks, avatars).
# Voiced build: words.js is rebuilt from the ElevenLabs alignment by /home/claude/vo.py logic (same as _work/day14/chunks.py).
import json, os
CH=[
("You've got your degree abroad. Now what?","You've got your *degree abroad.*|*Now what?*",["s04","polo_hmm"]),
("Many countries let graduates stay and work for a while.","Many countries let graduates|*stay and work* for a while.",["polo_yes","s02"]),
("Each country has its own route.","Each country has its *own route.*",["s22","think","s03"]),
("The UK has the Graduate visa. Canada has the Post-Graduation Work Permit.","UK: *Graduate visa.*|Canada: *Post-Graduation Work Permit.*",["s09","polo_idea"]),
("Australia has the Temporary Graduate visa. In the USA, F-1 students can use OPT.","Australia: *Temporary Graduate visa.*|USA: F-1 students can use *OPT.*",["s12","s00"]),
("Germany offers a residence permit to look for a job.","Germany: a *residence permit*|to *look for a job.*",["s08","polo_cool"]),
("But it's not automatic.","But it's *not automatic.*",["polo_oh","s07"]),
("You usually need an eligible course, and the deadlines to apply are strict, often before your student visa ends.","You usually need an *eligible course,*|and deadlines are strict, often|*before your student visa ends.*",["s13","polo_argh","headache","s15","polo_hmph"]),
("How long you can stay depends on the country, your study level, and sometimes your field.","How long you can stay depends on|the *country,* your *study level,*|and sometimes your *field.*",["polo_confused","s14","s10"]),
("And the rules change. For example, the UK Graduate visa becomes shorter from 2027.","And the *rules change.* For example, the UK|Graduate visa becomes *shorter from 2027.*",["s06","polo_sad","sad","angry"]),
("So plan from day one.","So *plan from day one.*",["s21","polo_chillbro","polo_goodjob"]),
("Check that your course qualifies, note your deadline, and keep your documents ready.","Check your *course qualifies,* note your|*deadline,* keep your *documents ready.*",["s11","s19","thumbs"]),
("Done right, post-study work gives you real experience, and sometimes a path to a longer-term work visa.","Done right, it gives you *real experience,*|and sometimes a path to a|*longer-term work visa.*",["s23","polo_haha","s16","s17","polo_sleeptime"]),
("Want to know the post-study options for your country? DM START to V Visa, or visit vvisa dot in.","Want the post-study options for your country?|*DM START* or visit vvisa.in",["polo_you","s01","polo_please","s05","s18","s20"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]]
    allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars used',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
