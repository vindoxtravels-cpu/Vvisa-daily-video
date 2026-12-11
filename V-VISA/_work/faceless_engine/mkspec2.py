import json,os,shutil,re,sys
sys.argv=[sys.argv[0]]
from mkspec import words_from
V={}
V[6]=dict(theme='green',seed=11,scenes=[
 dict(lines=[0],world='dark',hero=['short','fastest','approved'],prop=dict(type='clock',label='FASTEST VISAS ⚡')),
 dict(lines=[1],world='light',hero=['Ireland','weeks'],prop=dict(type='gauge',flag='🇮🇪',name='Ireland',text='4–6',value=6,max=14,unit='WEEKS',sub='typically, for a clean application')),
 dict(lines=[2],world='dark',hero=['Germany','weeks'],prop=dict(type='gauge',flag='🇩🇪',name='Germany',text='6–8',value=8,max=14,unit='WEEKS',sub='through the embassy route')),
 dict(lines=[3],world='light',hero=['UK','fastest','CAS'],prop=dict(type='gauge',flag='🇬🇧',name='UK',text='3–4',value=4,max=14,unit='WEEKS',sub='once your CAS is issued')),
 dict(lines=[4],world='dark',hero=['Canada','USA','months'],prop=dict(type='gauge',flag='🇨🇦',name='Canada / USA',text='3+',value=13,max=14,unit='MONTHS',sub='depends on the season')),
 dict(lines=[5],world='light',hero=['intake','country','matters'],prop=dict(type='calendar',title='YOUR INTAKE',chip='COUNTRY MATTERS',target=23,stamp='CHOOSE WISELY')),
 dict(lines=[6],world='dark',hero=['intake','month','timeline'],prop=dict(type='cta',kind='comment',text='September intake',sub='Comment your intake month 👇',contact=True)),
])
BR=lambda t,rows:dict(type='browser',url='visa-officer/review',title=t,rows=[dict(t=x,bad=True) for x in rows],stamp='REJECTED')
V[9]=dict(theme='charcoal',seed=13,scenes=[
 dict(lines=[0],world='dark',hero=['rejected','exact','check'],prop=dict(type='progress',title='YOUR DOCUMENTS',steps=['Docs','Apply','Review','Offer','Final'],stamp='REJECTED')),
 dict(lines=[1],world='dark',hero=['bank','deposits'],prop=BR('1 · Bank statement',['Big unexplained deposit','Right before applying'])),
 dict(lines=[2],world='dark',hero=['Statement','generic','copy-pasted'],prop=BR('2 · Statement of Purpose',['Copy-pasted text','Generic, not you'])),
 dict(lines=[3],world='dark',hero=['sponsor','relationship'],prop=BR('3 · Sponsor documents',['No clear relationship','Cannot be proved'])),
 dict(lines=[4],world='dark',hero=['gaps','unexplained'],prop=BR('4 · Education / work gaps',['Gap left unexplained','Officer asks why'])),
 dict(lines=[5],world='dark',hero=['four','rejection'],prop=dict(type='cta',kind='save',title='FIX THESE 4 FIRST',contact=True)),
 dict(lines=[6],world='dark',hero=['CHECK','review','documents'],prop=dict(type='cta',kind='comment',text='CHECK',sub="Comment 'CHECK' 📩",contact=True)),
])
def mk(n):
    cfg=V[n]; W=words_from(n); sc=[]
    for i,s in enumerate(cfg['scenes']):
        idx=[k for k,w in enumerate(W) if w['line'] in s['lines']]
        t0=0 if i==0 else max(0,W[idx[0]]['s']-.28)
        sc.append(dict(t0=t0,wa=idx[0],wb=idx[-1]+1,world=s['world'],hero=s.get('hero',[]),prop=s['prop']))
    for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
    dur=W[-1]['e']+1.3; sc[-1]['t1']=dur
    spec=dict(theme=cfg['theme'],seed=cfg['seed'],tag='STUDY ABROAD · TIPS',dur=round(dur,2),words=W,scenes=sc)
    d=f'v{n:02d}'; os.makedirs(d,exist_ok=True)
    open(f'{d}/spec.js','w').write('window.SPEC='+json.dumps(spec,ensure_ascii=False)+';')
    for f in ['index.html','engine.css','core.js','scene.js','props.js','render.js']: shutil.copy(f,f'{d}/{f}')
    shutil.copy('../../Logo/vvisa-logo-v2.png',f'{d}/logo.png')
    print(n,'dur',spec['dur'],[round(s['t0'],1) for s in sc])
for n in (6,9): mk(n)
