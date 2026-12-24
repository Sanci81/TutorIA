# az öt figura kiírása: ember_adat.js (tömörítve), a leírás a fejlécben
import pickle,json,base64,zlib,sys
import numpy as np
sys.path.insert(0,'/tmp/mh')
from ruha import *
SZULO={'medence':None,'derek':'medence','mellkas':'derek','nyak':'mellkas','fej':'nyak','copf':'fej'}
for o in 'BJ': SZULO.update({'vall'+o:'mellkas','felkar'+o:'vall'+o,'felkarx'+o:'felkar'+o,'alkar'+o:'felkar'+o,'alkarx'+o:'alkar'+o,'kez'+o:'alkar'+o,'ujj'+o:'kez'+o,'ujjk'+o:'ujj'+o,'ujjv'+o:'ujjk'+o,'huv'+o:'kez'+o,'huvk'+o:'huv'+o,'comb'+o:'medence','lab'+o:'comb'+o,'fejLab'+o:'lab'+o,'labujj'+o:'fejLab'+o})
puf=[]; hossz=0
def be(a,delta=False):   # tömb a közös pufferbe; delta: különbségek (jobban tömörödik); 16 bitnél külön bájtsík
    global hossz
    a=np.asarray(a); it=a.dtype.itemsize; al=a
    if delta: 
        b=a.astype(np.int64); d=b.copy(); d[1:]-=b[:-1]; H2=1<<(it*8-1); d=((d+H2)%(2*H2))-H2; d=((d<<1)^(d>>63)); al=d.astype(np.uint16 if it==2 else np.uint8)
    r=al.tobytes() if it==1 else np.frombuffer(al.tobytes(),np.uint8).reshape(-1,2).T.tobytes(); o=hossz; puf.append(r); hossz+=len(r); return [o,int(a.size),it,int(delta)]
def sorrend(t,n):   # gyorsítótár-barát sorrend: az első előfordulás szerint
    ix=np.full(n,-1,np.int64); k=0; f=t.reshape(-1)
    _,i=np.unique(f,return_index=True); u=f[np.sort(i)]; ix[u]=np.arange(len(u)); return u,ix[t]
def csomag(O,arc):
    h=ossze([H(x.v,x.t,x.w,{k:x.a[k] for k in('reg','u','q','s','ao','nn','d0','d1','d2','d3') if k in x.a}) for x in O])
    # háromszögek a legközelebbi előfordulás szerint; az arc (elmozduló) csúcsai előre
    N=len(h.v); mv=np.zeros(N); 
    if arc:
        for k in('d0','d1','d2','d3'):
            if k in h.a: mv=np.maximum(mv,np.abs(h.a[k]).max(1))
    elo=(mv>.0002); T=h.t; tk=elo[T].any(1); T=np.concatenate([T[tk],T[~tk]]); u,t=sorrend(T,N); 
    if arc: e=elo[u]; r=np.concatenate([np.where(e)[0],np.where(~e)[0]]); inv=np.empty(len(r),np.int64); inv[r]=np.arange(len(r)); u=u[r]; t=inv[t]; nf=int(e.sum())
    else: nf=0
    v=h.v[u]; n=h.a['nn'][u]; n=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); w=h.w[u].copy(); o=np.argsort(-w,axis=1)[:,:4]; ww=np.take_along_axis(w,o,1); ww/=ww.sum(1,keepdims=True); q=np.floor(ww*255+.5).astype(int); q[:,0]+=255-q.sum(1); o=np.where(q>0,o,0)
    P=np.round(v*16000).astype(np.int16); s={'n':len(u),'nf':nf,'p':[be(P[:,k],True) for k in range(3)],'nn':[be(np.round(n[:,k]*127).astype(np.int8),False) for k in range(3)],'bi':[be(o[:,k].astype(np.uint8),True) for k in range(4)],'bw':[be(q[:,k].astype(np.uint8),True) for k in range(4)]}
    g=lambda k,m=255:np.clip(np.round(h.a[k][u]*m),0,255).astype(np.uint8); rg=np.round(h.a['reg'][u]); rg=np.where(rg==3,32+np.round(np.clip(h.a['s'][u],0,1)*31),rg); s['f']=[be(rg.astype(np.uint8),True),be(g('u'),True),be(g('q'),True),be(g('ao'),True)]
    assert len(u)<65536; s['i']=be(t.reshape(-1).astype(np.uint16),True)
    if nf:
        for j,k in enumerate(('d0','d1','d2')): d=np.clip(np.round(h.a[k][u][:nf]*4000),-127,127).astype(np.int8); s[k]=[be(d[:,a],False) for a in range(3)]+([be(np.clip(np.round(h.a['d3'][u][:nf,j]*4000),-127,127).astype(np.int8),False)] if 'd3' in h.a else [])  # a negyedik: az idős arc
    return s

from alak import CSONT,tenyer,alak
from idos import idos
from scipy.spatial import cKDTree
def oreg_(k,d):   # az idős arc elmozdulása a közeli háló minden bőr-, szemöldök- és szempillapontján
    if k in('fiu','lany'): return
    v,e=idos(k); T=cKDTree(v[:13380])
    for h in d[0]:
        r=int(round(float(h.a['reg'][0]))); 
        if r in(2,11,15,14): dd,ii=T.query(h.v,k=3); w=1/np.maximum(dd,1e-5); w/=w.sum(1,keepdims=True); h.a['d3']=(e[ii]*w[...,None]).sum(1)
KI={'csont':CSONT,'szulo':[SZULO[c] for c in CSONT],'fajta':{}}
for k in ['fiu','lany','ferfi','no','szoknyas']:
    d=pickle.load(open(f'/tmp/mh/kesz_{k}.pkl','rb')); oreg_(k,d); f={'iz':[np.round(d['P'][c],4).tolist() for c in CSONT],'szem':[np.round(x,4).tolist() for x in d['szem']],'szr':round(d['szr'],4),'fejk':np.round(d['fejk'],4).tolist(),'ten':{o:tenyer(alak(k)[0],o) for o in 'BJ'}}
    for L in(0,1,2): f['l%d'%L]=csomag(d[L],L==0)
    for e in('sapka','taska'):
        if e in d: f[e]=csomag([d[e]],False)
    KI['fajta'][k]=f; print(k,[(f['l%d'%L]['n'],f['l%d'%L]['i'][1]//3,f['l%d'%L]['nf']) for L in(0,1,2)])
nyers=b''.join(puf); c=zlib.compress(nyers,9)[2:-4]; fej=json.dumps(KI,separators=(',',':'))
out='/* TutorIA Island – az emberek modelljei (alapháló: MakeHuman, CC0). Készítő: eszkozok/varos_teszt/modell/ember2 */\nwindow.EMBER_ADAT = {fej: '+fej+', hossz: '+str(len(nyers))+', z: "'+base64.b64encode(c).decode()+'"};\n'
open('/tmp/mh/ember_adat.js','w').write(out); print('nyers',len(nyers),'tomoritve',len(c),'js',len(out))
