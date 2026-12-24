import sys,subprocess,ctypes,pickle
from kieg import *
LIB=ctypes.CDLL('/tmp/mh/ao.so')
def ao(ov,ot,v,n,rays=96,maxd=.16,eps=.0012):
    f=lambda a:np.ascontiguousarray(a,np.float32); ov,v,n=f(ov),f(v),f(n); ot=np.ascontiguousarray(ot,np.int32); out=np.zeros(len(v),np.float32); p=lambda a,t=ctypes.c_float:a.ctypes.data_as(ctypes.POINTER(t)); LIB.ao(len(ov),p(ov),len(ot),p(ot,ctypes.c_int),len(v),p(v),p(n),rays,ctypes.c_float(maxd),ctypes.c_float(eps),p(out)); return out
def ritkit(h,cel,zar=None,nw=.6,sloppy=False,extra=()):
    if len(h.t)<=cel: return h
    n=h.a.get('nn',h.n()); A=[n]+[h.a[k][:,None]*s for k,s in extra]; A=np.concatenate(A,1).astype(np.float32); w=np.array([nw]*3+[1.]*len(extra),np.float32); z=np.zeros(len(h.v),np.uint8) if zar is None else np.asarray(zar,np.uint8)
    with open(f'/tmp/mh/be{os.getpid()}.bin','wb') as f: f.write(np.array([len(h.v),h.t.size,A.shape[1],int(cel)*3,int(sloppy)],np.uint32).tobytes()+h.v.astype(np.float32).tobytes()+A.tobytes()+w.tobytes()+z.tobytes()+h.t.astype(np.uint32).tobytes())
    subprocess.run(['node','/tmp/mh/ritkit.mjs',f'/tmp/mh/be{os.getpid()}.bin',f'/tmp/mh/ki{os.getpid()}.bin'],check=True,stdout=subprocess.DEVNULL); t=np.fromfile(f'/tmp/mh/ki{os.getpid()}.bin',np.uint32).reshape(-1,3).astype(np.int64); h.a['nn']=n; return H(h.v,t,h.w,h.a).tiszta()
import hajak; hajak.RITKIT[0]=ritkit
def kiegeszit(h,**k):
    for a,b in k.items():
        if a not in h.a: h.a[a]=np.full(len(h.v),float(b))
    if 'nn' not in h.a: h.a['nn']=h.n()
    return h
E3='expression/units/caucasian/'
def celok(k):   # pislogás, beszéd, mosoly: elmozdulások a teljes alaphálón
    A=ALAK[k]; alap,P=alak(k); D=[]
    for t in({E3+'eye-left-closure':1.0,E3+'eye-right-closure':1.0},{E3+'mouth-open':.55,E3+'mouth-corner-puller':.10,E3+'mouth-part-later':.15},{E3+'mouth-corner-puller':.55,'mouth/mouth-angles-up':.40,**lr('cheek','cheek-volume-incr',.18)}):
        reg=dict(A['t']); 
        for n,w in t.items(): reg[n]=reg.get(n,0)+w
        ALAK['_']={**A,'t':reg}; v2,_=alak('_'); D.append(v2-alap)
    # a pislogás a szem köré szűkítve
    d=D[0]; m=np.zeros(len(alap)); 
    for g in('helper-l-eye','helper-r-eye'): c=alap[np.unique(harom(csoport(g)))].mean(0); m=np.maximum(m,1-sima(.045,.075,np.linalg.norm(alap-c,axis=1)))
    D[0]=d*m[:,None]
    for g in('helper-l-eye','helper-r-eye'):
        for d in D: d[np.unique(harom(csoport(g)))]=0
    return alap,P,D
def ajakmaszk(v):
    a=np.abs(target('mouth/mouth-lowerlip-volume-incr')).sum(1); b=np.abs(target('mouth/mouth-upperlip-volume-incr')).sum(1); return np.clip(np.maximum(a/np.percentile(a[a>0],80),b/np.percentile(b[b>0],80))*1.15-.12,0,1)
def pirulas(v,P):
    c=[v[np.unique(harom(csoport(g)))].mean(0) for g in('helper-l-eye','helper-r-eye')]; R=abs(c[0][0]); y=c[0][1]; o=np.zeros(len(v))
    for s,q in((c[0],1),(c[1],-1)): p=np.array([s[0]*1.28,y-R*1.02,s[2]]); d=(v-p)/[R*.62,R*.50,R*1.3]; o=np.maximum(o,np.exp(-(d**2).sum(1))*.9)
    n=np.abs(target('nose/nose-scale-depth-incr')).sum(1); j=v[n>n.max()*.75].mean(0); d=(v-j)/(R*.34); o=np.maximum(o,np.exp(-(d**2).sum(1))*.62); o=np.where(EAR,np.maximum(o,.45),o)
    for a in 'BJ': d=(v-P['ujj'+a])/.05; o=np.maximum(o,np.exp(-(d**2).sum(1))*.35)
    return o
CEL={0:dict(fej=4300,kar=1180,lab=170,polo=1700,gal=280,nad=900,zok=90,cip=620,lod=0),1:dict(fej=980,kar=200,lab=48,polo=420,gal=80,nad=240,zok=24,cip=120,lod=1),2:dict(fej=230,kar=44,lab=20,polo=150,gal=0,nad=110,zok=0,cip=30,lod=2)}
RUHA={'fiu':dict(nad=dict(hossz=.86,szar=1.18),lab=(.86,1.70)),'lany':dict(nad=dict(hossz=1.24,szar=1.05),lab=(1.24,1.72)),'ferfi':dict(nad=dict(hossz=1.93,szar=1.06,egyenes=.066),lab=None),'no':dict(nad=dict(hossz=1.84,szar=1.02),lab=(1.84,1.93)),'szoknyas':dict(nad=None,lab=(1.0,1.98))}
def szoknya(v,P,pol,hossz=1.02):
    T=test(v); y0=P['labB'][1]+(P['combB'][1]-P['labB'][1])*(1-hossz); y1=P['medence'][1]+.105; h=feloszt(resz(v,'helper-skirt')); 
    # a derékrész a testhezálló alapból, alul a szoknya-segédháló: egy sugárfüggvényből új, sima háló
    c=np.array([0,0,(h.v[:,2].max()+h.v[:,2].min())/2]); m1=trimesh.Trimesh(h.v,h.t,process=False); th0=resz(v,'helper-tights'); kz=karcs(th0)+th0.w[:,[CI(x+o) for x in('kez','ujj','ujjk','ujjv','huv','huvk') for o in 'BJ']].sum(1); jo=kz[th0.t].max(1)<.1; m2=trimesh.Trimesh(th0.v,th0.t[jo],process=False); ny,nt=26,64; Y=np.linspace(y1,y0,ny); A=np.linspace(-np.pi,np.pi,nt,endpoint=False); R=np.zeros((ny,nt))
    for i,y in enumerate(Y):
        D=np.stack([np.sin(A),np.zeros(nt),np.cos(A)],1); O=np.tile(c+[0,y,0],(nt,1)); r=np.zeros(nt)
        for m in(m1,m2):
            loc,ri,_=m.ray.intersects_location(O,D,multiple_hits=True); dd=np.linalg.norm(loc-O[ri],axis=1); np.maximum.at(r,ri,dd)
        R[i]=r
    for i in range(ny):
        g=R[i]>.04; R[i]=np.interp(np.arange(nt),np.where(g)[0],R[i][g],period=nt) if g.any() else R[i-1]
    # domború, lefelé bővülő
    for i in range(1,ny): R[i]=np.maximum(R[i],R[i-1]*.997)
    from scipy.ndimage import gaussian_filter
    R=gaussian_filter(R,(1.2,1.6),mode=('nearest','wrap')); q=np.linspace(0,1,ny)[:,None]; R=R+.010+q*.020+q**1.3*.012*np.sin(A*9)[None]+.006*np.exp(-(q/.05)**2); X=np.stack([c[0]+R*np.sin(A),np.repeat(Y[:,None],nt,1)+.006*q*np.sin(A*9),c[2]+R*np.cos(A)],-1); vv,t=racs(X,zart=True); t=kifele_t(vv,t,np.array([0,(y0+y1)/2,c[2]])); from_=cKDTree(h.v); dd,ii=from_.query(vv,k=6); w=1/np.maximum(dd,1e-3); w/=w.sum(1,keepdims=True); W2=(h.w[ii]*w[...,None]).sum(1); k=H(vv,t,W2); k=kifele(k,T,.006); k.v=simit(k,2,.4); f=np.minimum(k.v[:,1]-y0-.004,9); k.a['f']=np.where(k.v[:,1]>(y0+y1)/2,(y1-k.v[:,1])+.002,k.v[:,1]-y0+.012); k.a['szegely']=np.repeat(np.minimum(Y-y0,9),nt); return k
def keszit(k,naplo=True):
    alk=k; v,P,D=celok(alk); F=Fej(v,P,k); R=RUHA[k]; gy=k in('fiu','lany'); K={}
    ajak=ajakmaszk(v); pir=pirulas(v,P)
    # --- bőr: teljes felbontás, a ruha alatti részek nélkül
    v1=v.copy()
    if k=='no': # a haj alatt lesimított fül
        t=harom(csoport('body')); jo=(fejsuly[t].min(1)>.25); hh=H(v,t[jo],SULY,{'i':np.arange(len(v)).astype(float)}).tiszta(); ful=EAR[hh.a['i'].astype(int)]; X=hh.v.copy(); M=szomszed(hh.t,len(X))
        for _ in range(300): Y=M@X; X[ful]=Y[ful]
        v1[hh.a['i'].astype(int)]=X
    b0=H(v1,harom(csoport('body')),SULY); 
    pol=polo(v,P,k) if k!='szoknyas' else polo(v,P,k,hossz=.045,derekbo=-.004)
    def bor_a(vv):   # mint a bor(), de tulajdonságokkal
        t=harom(csoport('body')); h=H(vv,t,SULY,{'ajak':ajak,'pir':pir,'d0':D[0],'d1':D[1],'d2':D[2]}); return h
    h0=bor_a(v1); g=bor(v1,P,lab=R['lab'],kezdo=h0); b=g; b.a['nn']=b.a.pop('n0'); b.a['nn']/=np.linalg.norm(b.a['nn'],axis=1,keepdims=True)
    b2=b
    if gy: b2=bor(v1,P,lab=(R['lab'][0],1.98),kezdo=bor_a(v1)); b2.a['nn']=b2.a.pop('n0'); b2.a['nn']/=np.linalg.norm(b2.a['nn'],axis=1,keepdims=True)
    gal=gyuru(pol,P); polh=szegely(pol,pol.a['f'],maszk=pol.v[:,1]<P['nyak'][1]-.10); 
    nad=nadrag(v,P,k,**R['nad']) if R['nad'] else szoknya(v,P,pol); nadh=szegely(nad,nad.a['f'])
    zok=zokni(v,P,R['lab'][1]-.03 if R['lab'] and gy else 1.78); cip=[cipo(v,P,o,**(dict(magas=-.012,orr=False) if k in('szoknyas',) else {})) for o in 'BJ']; cip1=[cipo(v,P,o,nt=14,fuzo=False,orr=gy) for o in 'BJ']
    szem=[H(v,harom(csoport(g)),SULY).tiszta() for g in('helper-l-eye','helper-r-eye')]; szk=[(s.v.max(0)+s.v.min(0))/2 for s in szem]; szr=float(np.mean([np.linalg.norm(s.v-c,axis=1).max() for s,c in zip(szem,szk)]))
    fog=H(v,harom(csoport('helper-upper-teeth')),SULY,{'d1':D[1]*0,'d2':D[2]*0}).tiszta(); pl=pilla(v,D[0],k)
    ki={}
    for L in(0,1,2):
        C=CEL[L]; O=[]; q=b if L<2 else b2; fe=(q.v[:,1]>P['nyak'][1]-.0); kr=(np.abs(q.v[:,0])>.17)&(q.v[:,1]<P['nyak'][1]-.02)&(q.w[:,[CI(x+o) for x in('felkar','felkarx','alkar','alkarx','kez','ujj','ujjk','ujjv','huv','huvk') for o in 'BJ']].sum(1)>.4)
        s=q.m()
        if L:   # a száj és az orrlyuk belseje messziről nem kell (a ritkításnál eltorzítaná az ajkat)
            e=ao(s.v,s.t,s.v,s.a['nn'],rays=48,eps=.0006,maxd=.022); szy=v[ajak>.6][:,1]; me=(np.abs(s.v[:,0])<.034)&(s.v[:,1]>szy.min()-.012)&(s.v[:,1]<szy.max()+.030)&(s.v[:,2]>F.c[2]+.02); be_=me&(e<.30); s.t=s.t[~be_[s.t].all(1)]; s=s.tiszta(); fe=(s.v[:,1]>P['nyak'][1]-.0); kr=(np.abs(s.v[:,0])>.17)&(s.v[:,1]<P['nyak'][1]-.02)&(s.w[:,[CI(x+o) for x in('felkar','felkarx','alkar','alkarx','kez','ujj','ujjk','ujjv','huv','huvk') for o in 'BJ']].sum(1)>.4)
        nf=int((fe[s.t].any(1)).sum()); nk=int((kr[s.t].any(1)).sum()); ossz=len(s.t); s.a['kr']=kr.astype(float); s.a['fe']=fe.astype(float)
        ke=sum(h for h in[C['kar']*2]); lb=C['lab']*2 if R['lab'] else 0; ny=int(ossz-nf-nk); 
        s=ritkit(s,nf+nk+max(lb+ (120 if L==0 else 30 if L==1 else 8),8),zar=((s.a['kr']>.5)|(s.a['fe']>.5)),nw=.3)
        s.a['perc']=sum(s.w[:,CI(x+o)]*w for o in 'BJ' for x,w in(('ujj',1),('ujjk',2),('ujjv',3),('huv',1),('huvk',2))); s=ritkit(s,len(s.t)-nk+ke,zar=(s.a['kr']<.5),nw=.25,extra=(('perc',.006 if L==0 else .003),)); s=ritkit(s,len(s.t)-nf+C['fej'],zar=(s.a['fe']<.5),nw=.8 if L<2 else .4,extra=(('ajak',.012 if L==0 else .022),) if L<2 else ())
        s.a['reg']=np.full(len(s.v),2.); s.a['u']=s.a.pop('ajak'); s.a['q']=s.a.pop('pir'); O.append(s)
        p=ritkit(polh.m(),C['polo'],nw=.5); p.a['reg']=np.zeros(len(p.v)); p.a['u']=np.clip(p.a['szegely']/.06,0,1); O.append(p)
        if C['gal']: g=ritkit(gal.m(),C['gal'],nw=.4); g.a['reg'][:]=10; O.append(g)
        n=nadh if L==0 or k=='szoknyas' else vag(nadh,P['medence'][1]-.004-nadh.v[:,1]); n=ritkit(n.m(),C['nad'],nw=.5); n.a['reg']=np.ones(len(n.v)); n.a['u']=np.clip(n.a['szegely']/.06,0,1); O.append(n)
        if C['zok'] and (gy or k in('ferfi',)): z=ritkit(zok.m(),C['zok']*2,nw=.4); z.a['reg']=np.full(len(z.v),12.); z.a['u']=np.clip(peremtav(z)/.06,0,1); O.append(z)
        for a,c in enumerate(cip if L==0 else cip1): c=ritkit(c.m(),C['cip'],nw=.35); O.append(c)
        hj=HAJAK[k](F,lod=min(L,1)); 
        if L==2: hj=hajak.tavoli(F,k)
        O.append(hj); hajv=hj
        if L<2:
            for s2 in szem: e=ritkit(s2.m(),999 if L==0 else 40); e.a['reg']=np.full(len(e.v),5.); O.append(e)
            br=szemoldok(v,P,k,L); d2=cKDTree(v[:13380]); _,ii=d2.query(br.v); br.a['d1']=D[1][ii]; br.a['d2']=D[2][ii]+np.array([0,.0016,0]); O.append(br)
        if L==0:
            for h in pl: h=h.m(); h.a['reg']=np.full(len(h.v),11.); O.append(h)
            f=fog.m(); f.a['reg']=np.full(len(f.v),7.); O.append(f)
        # sapka alatti haj: d1 helyén a lapulás (csak gyereknél)
        if gy and L==0:
            sp,pr=sapka(F,hj,0,hatul=12 if k=='fiu' else 42); hj.a['d1']=lapul(F,hj,pr); sp.a['d1']=np.zeros((len(sp.v),3)); ki['sapka']=sp; ts=hatizsak(v,P,polh,0); ki['taska']=ts
        for h in O: kiegeszit(h,u=0,q=0,s=.5,reg=0)
        ki[L]=O
        if naplo: print(k,'lod',L,'haromszog',sum(len(h.t) for h in O),[len(h.t) for h in O])
    # árnyékolás a teljes, összerakott testen
    def takar(h):   # a hajlapok szálasra foszló vége (q > 0,62) átlátszik: az ne vessen árnyékot a bőrre
        if h.a['reg'][0]!=3 or 'q' not in h.a: return h.t
        k=(h.a['s']>0)|(h.a['reg']!=3); return h.t[~((h.a['q'][h.t].mean(1)>.62)&k[h.t].all(1))]
    test_=ossze([H(h.v,takar(h),h.w) for h in ki[0] if h.a['reg'][0] not in(11,)]); 
    for L in(0,1,2):
        for h in ki[L]:
            r=h.a['reg'][0]; h.a['ao']=np.ones(len(h.v)) if r in(5,11,15) else ao(test_.v,test_.t,h.v,h.a['nn'],eps=.0015 if r!=3 else .003,maxd=.14 if r!=3 else .06)
    for n in('sapka','taska'):
        if n in ki: h=kiegeszit(ki[n]); tt=ossze([test_,H(h.v,h.t,h.w)]); h.a['ao']=ao(tt.v,tt.t,h.v,h.a['nn'],eps=.002)
    P=dict(P); P['copf']=hajak.lany.t0 if k=='lany' else P['fej'].copy(); ki['P']=P; ki['szem']=szk; ki['szr']=szr; ki['fejk']=F.c; return ki
if __name__=='__main__':
    for k in(sys.argv[1].split(',') if len(sys.argv)>1 else['fiu','lany','ferfi','no','szoknyas']):
        pickle.dump(keszit(k),open(f'/tmp/mh/kesz_{k}.pkl','wb'))
