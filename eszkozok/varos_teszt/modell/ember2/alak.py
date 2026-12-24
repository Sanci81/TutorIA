# testalkatok: célformák + enyhe stilizálás; kimenet: v (m, talp y=0), csontok, súlyok
from mh import *
E2='expression/units/caucasian/'
def pari(d): 
    o={}
    for k,w in d.items():
        if k.startswith('?'): o[k[1:].replace('?','l-')]=w
        o[k]=w
    return o
def lr(mappa,nev,w): return {f'{mappa}/l-{nev}':w,f'{mappa}/r-{nev}':w}
def GYv(eye=.7,cv=0.,orr=(.22,.25,.35),kp=.12,au=.35,extra={}):
    return {**lr('eyes','eye-scale-incr',eye),**lr('cheek','cheek-volume-incr',cv),**lr('eyes','eye-bag-decr',.9),'nose/nose-scale-horiz-decr':orr[0],'nose/nose-scale-depth-decr':orr[1],'nose/nose-point-up':orr[2],'nose/nose-scale-vert-decr':.2,'mouth/mouth-angles-up':au,E2+'mouth-corner-puller':kp,'neck/neck-scale-horiz-decr':.05,**extra}
m3=lambda x:{**lr('eyes','eye-height1-incr',x),**lr('eyes','eye-height2-incr',x),**lr('eyes','eye-height3-incr',x)}
def kor(g,b,x=0.):   # b = a kisgyerek-arány (0 = kb. 11 éves), x = a másik nem aránya az arcvonásokban
    if x:
        o={}; h={'male':'female','female':'male'}[g]
        for q,w in((g,1-x),(h,x)):
            for n,y in kor(q,b).items(): o[n]=o.get(n,0)+y*w
        return o
    return {f'macrodetails/caucasian-{g}-child':1-b,f'macrodetails/universal-{g}-child-averagemuscle-averageweight':1-b,f'macrodetails/caucasian-{g}-baby':b,f'macrodetails/universal-{g}-baby-averagemuscle-averageweight':b}
def feln(g): return {f'macrodetails/caucasian-{g}-young':1,f'macrodetails/universal-{g}-young-averagemuscle-averageweight':1}
ALAK={
 'fiu':{'t':{**kor('male',.04,.6),**GYv(cv=.2),**m3(.55)},'fej':1.29,'mag':1.84,'kez':1.08,'szem':(.30,.028),'szem2':dict(orr=.2,all=.08)},
 'lany':{'t':{**kor('female',.05),**GYv(cv=.15),**m3(.62)},'fej':1.28,'mag':1.84,'kez':1.05,'szem':(.29,.025),'szem2':dict(orr=.12,all=.08)},
 'ferfi':{'t':{**feln('male'),**GYv(eye=.4,orr=(.1,.15,.0),kp=.22,au=.3,extra={'nose/nose-scale-vert-decr':0,'neck/neck-scale-horiz-decr':0}),**m3(.25)},'fej':1.09,'mag':1.80,'kez':1.0,'szem':(.13,.0),'szem2':dict(orr=.05)},
 'no':{'t':{**feln('female'),**GYv(eye=.5,orr=(.2,.2,.1),kp=.22,au=.3,extra={'nose/nose-scale-vert-decr':.1}),**m3(.35)},'fej':1.11,'mag':1.78,'kez':1.0,'szem':(.18,.008),'szem2':dict(orr=.1,all=.03)},
}
for _k in ALAK.values(): _k['t'].update(lr('armslegs','hand-fingers-distance-decr',.85))
ALAK['szoknyas']=ALAK['no']
# a 163 csont összevonása 21-re
def cs(b):
    o='B' if b.endswith('.L') else 'J' if b.endswith('.R') else ''; n=b.rsplit('.',1)[0] if o else b
    if n in('root','spine05'): return 'medence'
    if n in('spine04','spine03'): return 'derek'
    if n in('spine02','spine01','breast'): return 'mellkas'
    if n.startswith('neck'): return 'nyak' if n!='neck03' else 'fej'
    if n in('clavicle',): return 'vall'+o
    if n=='upperarm02': return 'felkarx'+o
    if n.startswith('shoulder') or n.startswith('upperarm'): return 'felkar'+o
    if n=='lowerarm02': return 'alkarx'+o
    if n.startswith('lowerarm'): return 'alkar'+o
    if n=='finger1-1': return 'huv'+o
    if n.startswith('finger1'): return 'huvk'+o
    if n=='wrist' or n.startswith('metacarpal'): return 'kez'+o
    if n.startswith('finger'): return {'1':'ujj','2':'ujjk','3':'ujjv'}[n[-1]]+o
    if n=='pelvis': return 'medence'
    if n.startswith('upperleg'): return 'comb'+o
    if n.startswith('lowerleg'): return 'lab'+o
    if n=='foot': return 'fejLab'+o
    if n.startswith('toe'): return 'labujj'+o
    return 'fej'
CSONT=['medence','derek','mellkas','nyak','fej','copf']+[a+o for o in 'BJ' for a in ('vall','felkar','felkarx','alkar','alkarx','kez','ujj','ujjk','ujjv','huv','huvk','comb','lab','fejLab','labujj')]
KEZE=('kez','ujj','ujjk','ujjv','huv','huvk')
IZ={'medence':'root____head','derek':'spine04____head','mellkas':'spine02____head','nyak':'neck01____head','fej':'head____head'}
for o,L in(('B','L'),('J','R')):
    for a,b in(('vall','clavicle'),('felkar','upperarm01'),('felkarx','upperarm02'),('alkar','lowerarm01'),('alkarx','lowerarm02'),('kez','wrist'),('ujj','finger3-1'),('ujjk','finger3-2'),('ujjv','finger3-3'),('huv','finger1-1'),('huvk','finger1-2'),('comb','upperleg01'),('lab','lowerleg01'),('fejLab','foot'),('labujj','toe3-1')): IZ[a+o]=f'{b}.{L}____head'
c_o=lambda b:'B' if b.endswith('.L') else 'J'
SULY=np.zeros((len(V0),len(CSONT)))
for b,l in W.items():
    c=CSONT.index(cs(b)); sh=b.startswith('shoulder')
    for i,w in l:
        SULY[i,c]+=w*(.5 if sh else 1)
        if sh: SULY[i,CSONT.index('vall'+c_o(b))]+=w*.5
SULY/=np.maximum(SULY.sum(1,keepdims=True),1e-9)
FEJB=[b for b in W if cs(b)=='fej' and not b.startswith('neck')]
fejsuly=np.zeros(len(V0))
for b in FEJB:
    for i,w in W[b]: fejsuly[i]+=w
for i,w in W['neck03']: fejsuly[i]+=w*.55
for i,w in W['neck02']: fejsuly[i]+=w*.2
fejsuly=np.clip(fejsuly,0,1)
def szemnagy(v,k,be=0.,R=.40,orr=0.,all=0.):   # a szemkörnyék lágy nagyítása (dm-ben), kisebb orr, keskenyebb áll
    for g,q in(('helper-l-eye',1),('helper-r-eye',-1)):
        u=np.unique(harom(csoport(g))); c=v[u].mean(0); d=v-c; r=np.linalg.norm(d*[1,1.15,1],axis=1); w=np.exp(-np.maximum(r-.13,0)**2/(2*(R*.5)**2)); m=(fejsuly>.3)|np.isin(np.arange(len(v)),u); w=w*m; w[u]=1; v=v+d*(k*w)[:,None]*[1,1,.55]; v[:,0]-=q*be*w; e=v[u]; ce=e.mean(0)
        # a szemgolyó maradjon gömb
        l=np.linalg.norm(e-ce,axis=1); v[u]=ce+(e-ce)/l[:,None]*np.median(l)
    if orr:
        n=np.abs(target('nose/nose-scale-depth-incr')).sum(1); c=v[n>n.max()*.35].mean(0); d=v-c; w=np.exp(-(d**2).sum(1)/(2*.17**2))*(fejsuly>.5); v=v-d*(orr*w)[:,None]
    if all:
        y=izulet(v,'head____head')[1]; yb=v[harom(csoport('helper-l-eye'))].reshape(-1,3)[:,1].mean(); w=np.clip((yb-.15-v[:,1])/.9,0,1)*np.clip((v[:,2]-.2)/.6,0,1)*np.clip(fejsuly*1.3-.3,0,1); v=v*np.stack([1-all*w,np.ones(len(v)),np.ones(len(v))],1)
    return v
def alak(k):
    A=ALAK[k]; v=szemnagy(test(A['t']),*A.get('szem',(0,)),**A.get('szem2',{})); P={c:izulet(v,j) for c,j in IZ.items()}
    # nagyobb fej (a nyakcsuklóhoz képest), sima átmenettel
    c=P['fej']+np.array([0,.15,0]); v=v+(v-c)*((A['fej']-1)*fejsuly)[:,None]
    for o in 'BJ':
        q=SULY[:,[CSONT.index(x+o) for x in KEZE]].sum(1); v=v+(v-P['kez'+o])*((A['kez']-1)*q)[:,None]
    P={c:izulet(v,j) for c,j in IZ.items()}
    b=np.unique(harom(csoport('body'))); y0,y1=v[b,1].min(),v[b,1].max(); m=A['mag']/(y1-y0)
    f=lambda x:(x-np.array([0,y0,0]))*m
    v=f(v); P={c:f(p) for c,p in P.items()}
    return v,P

def tenyer(v0,o):   # TENYER: a kéz iránya, a hüvelykujj felőli oldalirány, a tenyér felé mutató normális; az ujjízületek tengelyei; a hüvelykujj két perce (alaptartásban)
    L='L' if o=='B' else 'R'; J=lambda x,b='head':izulet(v0,f'{x}.{L}____{b}'); w,f2,f5,f3=[J(x) for x in('wrist','finger2-1','finger5-1','finger3-1')]; e=lambda x:x/np.linalg.norm(x); d=e(f3-w); l=f2-f5; l-=d*(l@d); l=e(l); n=np.cross(d,l); n=n if n[1]<0 else -n
    T=[]
    for k in '123':
        a=e(J(f'finger2-{k}')-J(f'finger5-{k}')); T.append(a if a@np.cross(d,n)>0 else -a)
    return [np.round(x,4).tolist() for x in(d,l,n,*T,e(J('finger1-2')-J('finger1-1')),e(J('finger1-3','tail')-J('finger1-2')),J('finger3-3','tail'))]
