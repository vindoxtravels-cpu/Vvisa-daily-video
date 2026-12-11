import json,sys,re,os
SPEED=1.10
def words_from(n):
    a=json.load(open(f'vo/s{n:02d}.json')); al=a['alignment']; ch=al['characters']; st=al['character_start_times_seconds']; en=al['character_end_times_seconds']
    W=[];cur='';s=None;e=None;line=0
    for c,x,y in zip(ch,st,en):
        if c in ' \n':
            if cur and re.fullmatch(r'[—–-]+',cur): cur=''
            if cur: W.append(dict(w=cur,s=s/SPEED,e=e/SPEED,line=line)); cur=''
            if c=='\n': line+=1
        else:
            if not cur: s=x
            cur+=c; e=y
    if cur: W.append(dict(w=cur,s=s/SPEED,e=e/SPEED,line=line))
    return W
FL=lambda *a:list(a)
V={}
V[1]=dict(theme='mint',seed=1,scenes=[
 dict(lines=[0],world='light',hero=['country','answer'],prop=dict(type='globe',flags=['🇺🇸','🇬🇧','🇨🇦','🇦🇺','🇩🇪'])),
 *[dict(lines=[i+1],world=('dark' if i%2==0 else 'light'),hero=hh,prop=dict(type='countryCard',all=['🇺🇸','🇬🇧','🇨🇦','🇦🇺','🇩🇪'],idx=i,flag=fl,name=nm,sub=sb,good=g,bad=b_,fit=ft,fitLabel='FIT DEPENDS ON YOU'))
   for i,(fl,nm,sb,g,b_,ft,hh) in enumerate([
    ('🇺🇸','USA','RESEARCH & TECH','Best for research','Tough visa, high cost',.55,['USA','research','tough','expensive']),
    ('🇬🇧','UK','ONE-YEAR MASTER\'S','Fast, affordable degree','Short work window',.7,['UK','one-year','affordable']),
    ('🇨🇦','Canada','PR PATHWAY','Strong PR pathway','Slower processing now',.65,['Canada','PR','longer']),
    ('🇦🇺','Australia','WORK RIGHTS','Great part-time work rights','Living costs rising',.6,['Australia','part-time','rising']),
    ('🇩🇪','Germany','LOW TUITION','Almost free tuition','German needed for jobs',.6,['Germany','free','German'])])],
 dict(lines=[6],world='light',hero=['best','YOUR'],prop=dict(type='equation',items=[dict(e='📚',t='YOUR COURSE'),dict(e='💰',t='YOUR BUDGET'),dict(e='🌍',t='BEST COUNTRY')])),
 dict(lines=[7],world='dark',hero=['course','comments'],prop=dict(type='cta',kind='comment',text='MS in Data Science',sub='Comment your course 👇',contact=True)),
])
V[2]=dict(theme='charcoal',seed=3,scenes=[
 dict(lines=[0],world='dark',hero=['tuition','half'],prop=dict(type='stackbar')),
 *[dict(lines=[i+1],world='dark',hero=hh,prop=dict(type='receipt',active=i,items=ITEMS)) for i,hh in enumerate([['8,000','15,000','biometric'],['10,000','20,000','airport'],['15,000','minimum','winter'],['SIM','bank','grocery']]) for ITEMS in [[dict(e='📝',t='Visa biometric + courier',lo=8,hi=15),dict(e='🏨',t='Airport pickup + temp stay',lo=10,hi=20),dict(e='🧥',t='Winter clothing',lo=15,hi=15),dict(e='📱',t='SIM, bank, first groceries',lo=5,hi=10)]]],
 dict(lines=[5],world='dark',hero=['40,000','60,000','month'],prop=dict(type='receipt',total=True,items=[dict(e='📝',t='Visa biometric + courier',lo=8,hi=15),dict(e='🏨',t='Airport pickup + temp stay',lo=10,hi=20),dict(e='🧥',t='Winter clothing',lo=15,hi=15),dict(e='📱',t='SIM, bank, first groceries',lo=5,hi=10)])),
 dict(lines=[6],world='dark',hero=['Save','first','month'],prop=dict(type='cta',kind='save',title='SAVE THIS POST',contact=True)),
])
V[4]=dict(theme='teal',seed=5,scenes=[
 dict(lines=[0],world='dark',hero=['scholarships','nobody'],prop=dict(type='scholar',fan=True)),
 *[dict(lines=[i+1],world=('dark' if i%2==0 else 'light'),hero=hh,prop=dict(type='scholar',idx=i,total=5,flag=fl,name=nm,sub=sb,perks=pk,badge=bd))
   for i,(fl,nm,sb,pk,bd,hh) in enumerate([
    ('🇩🇪','DAAD','Germany',[dict(e='🎓',t='Tuition'),dict(e='💶',t='Stipend'),dict(e='✈️',t='Travel')],'FULLY FUNDED',['DAAD','fully','funded']),
    ('🇬🇧','Chevening','United Kingdom',[dict(e='📘',t='Master\'s'),dict(e='🤝',t='Alumni network')],'FULLY FUNDED',['Chevening','fully','alumni']),
    ('🇨🇦','Vanier','Canada Graduate Scholarship',[dict(e='🔬',t='Top research students')],'UP TO $50K / YR',['Vanier','50,000','dollars']),
    ('🇦🇺','Australia Awards','Developing-country applicants',[dict(e='🏠',t='Living costs')],'FULLY FUNDED',['Australia','Awards','living']),
    ('🇪🇺','Erasmus Mundus','2+ European countries',[dict(e='🌍',t='One application')],'FULLY FUNDED',['Erasmus','Mundus','one'])])],
 dict(lines=[6],world='light',hero=['every','early'],prop=dict(type='calendar',title='NEXT INTAKE',chip='EVERY YEAR',target=23,stamp='APPLY EARLY')),
 dict(lines=[7],world='dark',hero=['SCHOLARSHIP','full','list'],prop=dict(type='cta',kind='comment',text='SCHOLARSHIP',sub='Comment SCHOLARSHIP 📩',contact=True)),
])
V[5]=dict(theme='green',seed=7,scenes=[
 dict(lines=[0],world='dark',hero=['without','IELTS','Yes'],prop=dict(type='strike',word='IELTS',sub='NOT ALWAYS REQUIRED')),
 dict(lines=[1],world='light',hero=['Germany','Duolingo'],prop=dict(type='toggles',flag='🇩🇪',name='Germany',sub='MANY PROGRAMS',rows=[dict(t='Duolingo score',s='accepted by many programs'),dict(t='English-medium education proof',s='as supporting proof')])),
 dict(lines=[2],world='dark',hero=['Canada','MOI'],prop=dict(type='toggles',flag='🇨🇦',name='Canada',sub='SELECT COLLEGES',rows=[dict(t='MOI letter',s='studied in English throughout'),dict(t='Selected colleges only',s='confirm per college')])),
 dict(lines=[3],world='light',hero=['France','waive','master\'s'],prop=dict(type='toggles',flag='🇫🇷',name='France + EU',sub='SOME UNIVERSITIES',rows=[dict(t='English-taught master\'s',s='IELTS may be waived'),dict(t='Varies by university',s='always verify')])),
 dict(lines=[4],world='dark',hero=['catch','university','decides'],prop=dict(type='browser',url='university.edu/english-requirements',title='English requirements',rows=[dict(t='IELTS / TOEFL accepted'),dict(t='Duolingo accepted?',hl=True),dict(t='MOI letter accepted?',hl=True)],stamp='UNIVERSITY DECIDES')),
 dict(lines=[5],world='light',hero=['wrong','rejected','final'],prop=dict(type='progress',title='YOUR APPLICATION',steps=['Docs','Apply','Review','Offer','Final'],stamp='REJECTED')),
 dict(lines=[6],world='dark',hero=['DM','university','free'],prop=dict(type='cta',kind='dm',text='My target university is…',sub='DM us for a free check 📩',contact=True)),
])
V[7]=dict(theme='mint',seed=9,scenes=[
 dict(lines=[0],world='dark',hero=['hours','allowed'],prop=dict(type='clock',label='HOW MANY HOURS?')),
 dict(lines=[1],world='light',hero=['Canada','24','unlimited'],prop=dict(type='gauge',flag='🇨🇦',name='Canada',value=24,max=40,unit='HRS / WEEK',sub='during term · unlimited in scheduled breaks')),
 dict(lines=[2],world='dark',hero=['UK','20'],prop=dict(type='gauge',flag='🇬🇧',name='UK',value=20,max=40,unit='HRS / WEEK',sub='for most student visas')),
 dict(lines=[3],world='light',hero=['Australia','48','24'],prop=dict(type='gauge',flag='🇦🇺',name='Australia',value=48,max=60,unit='HRS / FORTNIGHT',sub='roughly 24 hours a week on average')),
 dict(lines=[4],world='dark',hero=['Germany','140','280'],prop=dict(type='gauge',flag='🇩🇪',name='Germany',value=140,max=365,unit='FULL DAYS / YEAR',sub='or 280 half days · tracked carefully')),
 dict(lines=[5],world='light',hero=['USA','on-campus','CPT','OPT'],prop=dict(type='gauge',flag='🇺🇸',name='USA',text='YR 1',value=1,max=4,unit='ON-CAMPUS ONLY',sub='off-campus needs special authorization')),
 dict(lines=[6],world='dark',hero=['risk','number','visa'],prop=dict(type='limitbar')),
 dict(lines=[7],world='light',hero=['Save','budget'],prop=dict(type='cta',kind='save',title='SAVE THIS POST',contact=True)),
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
    for f in ['index.html','engine.css','core.js','scene.js','props.js','render.js','logo.png']:
        src=f'eng/{f}'; dst=f'{d}/{f}'
        if os.path.lexists(dst): os.remove(dst)
        os.symlink(os.path.abspath(src),dst)
    print(n,spec['theme'],'dur',spec['dur'],'scenes',[(round(s['t0'],1)) for s in sc])
if __name__=='__main__':
    for n in map(int,sys.argv[1:]): mk(n)
