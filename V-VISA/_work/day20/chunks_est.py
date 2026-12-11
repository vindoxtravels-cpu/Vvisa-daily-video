# Day 20 caption chunks: (tts text, display text with *hero* and | line breaks, avatars)
import json, os
CH=[
("Biometrics and medicals sound scary. They're actually simple. Let's break them down, step by step.","*Biometrics and medicals*|sound scary. They're actually *simple.*|Let's break them down, *step by step.*",["s07","polo_oh","s14","s08","polo_haha"]),
("First, biometrics. That's just your fingerprints and a photo.","*First, biometrics.* That's just|your *fingerprints and a photo.*",["s22","polo_hmm","s01"]),
("After you apply, many countries send you an instruction letter. You book a slot at a visa application centre, and give them there.","After you apply, many countries send|an *instruction letter.* You *book a slot*|at a *visa application centre.*",["s21","s12","polo_idea","s09","s18"]),
("Carry your passport and that letter. And book early, because slots can fill up fast.","Carry your *passport and that letter.*|And *book early,* because slots|can *fill up fast.*",["s06","polo_cool","s16","s02"]),
("Next, medicals. Some countries ask for a health check, or a TB test, before the visa.","*Next, medicals.* Some countries ask for|a *health check* or a *TB test*|before the visa.",["s10","think","polo_confused","s13"]),
("Here's the catch. It must be done by a doctor or clinic approved by that country. A report from your family doctor won't count.","Here's the catch: it must be done by a|*doctor or clinic approved by that country.*|A *family doctor's report* won't count.",["s19","polo_argh","angry","polo_hmph","s15","sad"]),
("Answer the health questions honestly, never hide anything, and keep your receipt or reference number safe.","Answer the health questions *honestly,*|never hide anything, and keep your|*receipt or reference number safe.*",["s03","s11","polo_chillbro","thumbs","polo_goodjob"]),
("Not every country needs a medical, and rules change. So always check the official website for your visa.","*Not every country* needs a medical,|and *rules change.* So always check|the *official website* for your visa.",["polo_sleeptime","s17","headache","polo_sad","s05"]),
("Want help with your biometrics and medical steps? DM START to V Visa, or visit vvisa dot in.","Want help with your biometrics|and medical steps? *DM START* to|V-Visa or visit *vvisa.in*",["polo_please","s20","polo_you","s00","s04","polo_yes","s23"]),
]
if __name__=='__main__':
    used=[a for c in CH for a in c[2]];allav=sorted(f[:-4] for f in os.listdir('av'))
    print('avatars',len(set(used)),'dups',[a for a in set(used) if used.count(a)>1],'missing',set(allav)-set(used),'unknown',set(used)-set(allav))
    print('words',sum(len(c[0].split()) for c in CH),'chars',len(' '.join(c[0] for c in CH)))
    for t,d,a in CH:
        # sanity: display words vs spoken
        print(len(t.split()),len(d.replace('|',' ').split()))
