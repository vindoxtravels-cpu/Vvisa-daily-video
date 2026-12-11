import json,sys,subprocess,os
n=int(sys.argv[1]); d=f'v{n:02d}'
s=open(f'{d}/spec.js').read(); spec=json.loads(s[len('window.SPEC='):-1])
sf=json.load(open(f'{d}/sfx.json'))
sc=spec['scenes']; secs=[]
for i,x in enumerate(sc):
    secs.append([round(x['t0'],2), 'half' if i==0 else ('outro' if i==len(sc)-1 else ('full' if i%2 else 'half'))])
fx=[[round(x['t0'],2),'impact'] for i,x in enumerate(sc) if i>0 and i%2==1]
fx.append([round(sc[-1]['t0'],2),'riser_short'])
tl=dict(dur=spec['dur'],anchor=0.25,sections=secs,sfx=sf,music_fx=fx)
json.dump(tl,open(f'{d}/timeline.json','w'))
subprocess.check_call(['python3','/mnt/user-data/uploads/V-VISA/_work/template/synth.py',f'{d}/timeline.json',f'{d}/music.wav',f'{d}/sfx.wav'])
vo={1:'s01',2:'s02',4:'s04',5:'s05',7:'s07'}[n]
subprocess.check_call(['bash','mix2.sh',f'{d}/part_0.mp4',f'{d}/music.wav',f'{d}/sfx.wav',f'vo/{vo}.mp3',f'{d}/out.mp4',str(spec['dur'])])
print('mixed',d)
