import json
SP=1.07
A=json.load(open('align.json'));C=A['characters'];S=A['character_start_times_seconds'];E=A['character_end_times_seconds']
tts=''.join(C)
# (tts substring, display text with *hero* and | linebreak, avatars)
CH=[
("Got an offer from an Irish university? Brilliant!","Got an *offer* from an|Irish university? *Brilliant!*",["s04","polo_yes","s23"]),
("But your offer is not your visa.","But your offer is *not your visa.*",["s07","polo_oh"]),
("From India, you need a long-stay study visa, called a D visa.","From India, you need a long-stay|study visa, called a *D visa.*",["s02","s20","polo_hmm"]),
("Here are the basics.","Here are the *basics.*",["s00","polo_cool"]),
("Step one: the right course.","*Step one:* the right course.",["s09"]),
("It must be a full-time course on Ireland's official list of eligible programmes.","A *full-time* course on Ireland's|*official list* of eligible programmes.",["s22","s10","think"]),
("Keep your offer letter and your fee receipt safe.","Keep your offer letter and|your *fee receipt* safe.",["s12","polo_goodjob"]),
("Step two: apply online.","*Step two:* apply online.",["polo_idea"]),
("Fill the visa form on the official AVATS website.","Fill the visa form on the|official *AVATS* website.",["s16","s14"]),
("Then send your passport, offer letter, proof of funds, English test result and medical insurance.","Passport, offer letter, *proof of funds,*|English test and *medical insurance.*",["s03","polo_chillbro","s21"]),
("Make sure every document matches.","Make sure every document *matches.*",["s19","thumbs"]),
("Step three: register after you land.","*Step three:* register after you land.",["s06"]),
("You'll get an Irish Residence Permit card, with Stamp 2 for students.","You'll get an *Irish Residence Permit*|card, with *Stamp 2* for students.",["s17","polo_confused"]),
("It shows your permission to stay as a student.","It shows your *permission to stay*|as a student.",["s13","s05"]),
("Keep your story simple: why Ireland, why this course, and how you'll pay.","Keep it *simple:* why Ireland,|why this course, how you'll pay.",["polo_please","s11","headache"]),
("Answer honestly, in your own words.","Answer *honestly,* in your own words.",["polo_haha","s08","sad","polo_sad"]),
("Rules and amounts can change, so always check the official Irish immigration website.","Rules can change, so check the|*official Irish immigration website.*",["polo_hmph","s15","angry","polo_argh","polo_sleeptime"]),
("Planning for Ireland? DM START to V Visa, or visit vvisa dot in.","Planning for Ireland?|*DM START* or visit vvisa.in",["polo_you","s01","s18"]),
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
