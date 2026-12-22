# ruhák: a MakeHuman „helper-tights” felületéből vágva, lazítva; a súlyokat a testtől öröklik
from alak import *
import scipy.sparse as sp
class H:   # háló: v, t, és csúcsonkénti tömbök (súly w, egyéb a['nev'])
    def __init__(s,v,t,w,a=None): s.v=np.asarray(v,float); s.t=np.asarray(t); s.w=np.asarray(w,float); s.a=dict(a or {})
    def tiszta(s):
        u,ix=np.unique(s.t,return_inverse=True); return H(s.v[u],ix.reshape(-1,3),s.w[u],{k:x[u] for k,x in s.a.items()})
    def m(s): return H(s.v.copy(),s.t.copy(),s.w.copy(),{k:x.copy() for k,x in s.a.items()})
    def n(s): return normal(s.v,s.t)
def ossze(L):
    o=0;T=[]
    for h in L: T.append(h.t+o); o+=len(h.v)
    K=set().union(*[set(h.a) for h in L]); A={}
    for k in K:
        d=[h.a[k] if k in h.a else None for h in L]; mm=next(x for x in d if x is not None); A[k]=np.concatenate([x if x is not None else np.zeros((len(h.v),)+mm.shape[1:]) for x,h in zip(d,L)])
    return H(np.concatenate([h.v for h in L]),np.concatenate(T),np.concatenate([h.w for h in L]),A)
def vag(h,f):   # megtartja, ahol f>0; a határon pontosan vág
    f=np.asarray(f,float).copy(); f[np.abs(f)<1e-7]=1e-7; v=[h.v];w=[h.w];a={k:[x] for k,x in h.a.items()}; n=len(h.v); uj={}; T=[]; I=[];J=[];S=[]
    def el(i,j):
        k=(min(i,j),max(i,j))
        if k not in uj: uj[k]=n+len(I); s=f[k[0]]/(f[k[0]]-f[k[1]]); I.append(k[0]);J.append(k[1]);S.append(s)
        return uj[k]
    for x in h.t:
        g=f[x]>0; c=g.sum()
        if c==3: T.append(list(x))
        elif c==1:
            i=int(np.argmax(g)); p,q,r=x[i],x[(i+1)%3],x[(i+2)%3]; T.append([p,el(p,q),el(p,r)])
        elif c==2:
            i=int(np.argmin(g)); p,q,r=x[i],x[(i+1)%3],x[(i+2)%3]; A,B=el(p,q),el(p,r); T+=[[A,q,r],[A,r,B]]
    if I:
        I=np.array(I);J=np.array(J);S=np.array(S)[:,None]; mix=lambda x:(x[I]*(1-S.reshape((-1,)+(1,)*(x.ndim-1)))+x[J]*S.reshape((-1,)+(1,)*(x.ndim-1)))
        return H(np.concatenate([h.v,mix(h.v)]),np.array(T),np.concatenate([h.w,mix(h.w)]),{k:np.concatenate([x,mix(x)]) for k,x in h.a.items()}).tiszta()
    return H(h.v,np.array(T),h.w,h.a).tiszta()
def hegeszt(h,e=1e-5):
    k=np.round(h.v/e).astype(np.int64); _,i,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); t=inv[h.t]; t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
    return H(h.v[i],t,h.w[i],{a:x[i] for a,x in h.a.items()}).tiszta()
def szomszed(t,n):
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); e=np.concatenate([e,e[:,::-1]]); M=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(n,n)).tocsr(); M.data[:]=1; d=np.asarray(M.sum(1)).ravel(); return sp.diags(1/np.maximum(d,1))@M
def perem(t):   # határélek: irányított (i->j) párok
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]); k=set(map(tuple,e)); return np.array([x for x in map(tuple,e) if (x[1],x[0]) not in k])
def simit(h,n,l=.5,fix=None,X=None):
    M=szomszed(h.t,len(h.v)); x=h.v.copy() if X is None else X.copy()
    m=np.ones(len(h.v)) if fix is None else 1-np.asarray(fix,float)
    for _ in range(n): x=x+(M@x-x)*(l*m[:,None] if x.ndim>1 else l*m)
    return x
def peremtav(h):   # távolság a legközelebbi peremtől (m), hálóúton
    import heapq
    d=np.full(len(h.v),9.); b=perem(h.t)
    if not len(b): return d
    for i in np.unique(b): d[i]=0
    N=[[] for _ in h.v]
    for x in h.t:
        for a,c in((0,1),(1,2),(2,0)): N[x[a]].append(x[c]);N[x[c]].append(x[a])
    q=[(0.,int(i)) for i in np.unique(b)]; heapq.heapify(q)
    while q:
        k,i=heapq.heappop(q)
        if k>d[i]+1e-12: continue
        for j in N[i]:
            z=k+np.linalg.norm(h.v[i]-h.v[j])
            if z<d[j]-1e-9: d[j]=z; heapq.heappush(q,(z,j))
    return d
def gradiens(h,f):   # a skalármező iránya a felületen (csúcsonként, simítva)
    a,b,c=h.v[h.t[:,0]],h.v[h.t[:,1]],h.v[h.t[:,2]]; N=np.cross(b-a,c-a); A=np.maximum((N*N).sum(1,keepdims=True),1e-16); g=(np.cross(N,c-b)*f[h.t[:,0]][:,None]+np.cross(N,a-c)*f[h.t[:,1]][:,None]+np.cross(N,b-a)*f[h.t[:,2]][:,None])/A
    ar=np.sqrt(A); G=np.zeros_like(h.v)
    for k in range(3): np.add.at(G,h.t[:,k],g*ar)
    G/=np.maximum(np.linalg.norm(G,axis=1,keepdims=True),1e-9); return G
def szegely(h,f,be=.005,fel=.014,maszk=None):   # a perem visszahajtva: vastagnak látszó szél; f nő a ruha belseje felé
    b=perem(h.t)
    if maszk is not None: b=np.array([e for e in b if maszk[e[0]] and maszk[e[1]]])
    if not len(b): return h
    n=h.n(); u=np.unique(b); ix={int(i):k for k,i in enumerate(u)}; d=gradiens(h,f)[u]; m=n[u]
    # a peremmenti irányok és normálisok kisimítása a szomszédos peremcsúcsokkal
    S=[[] for _ in u]
    for i,j in b: S[ix[int(i)]].append(ix[int(j)]); S[ix[int(j)]].append(ix[int(i)])
    for _ in range(6): d=np.array([d[k]*.5+.5*np.mean([d[q] for q in S[k]],axis=0) for k in range(len(u))]); m=np.array([m[k]*.5+.5*np.mean([m[q] for q in S[k]],axis=0) for k in range(len(u))])
    d-=m*(d*m).sum(1,keepdims=True); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); m/=np.maximum(np.linalg.norm(m,axis=1,keepdims=True),1e-9)
    N=len(h.v); K=len(u); a0=h.v[u]-d*.0015-m*be*.35; a1=h.v[u]-m*be; a2=a1+d*fel-m*be*.3; v=np.concatenate([h.v,a0,a1,a2]); T=[]
    for i,j in b:
        p,q=ix[int(i)],ix[int(j)]; L=[(int(i),int(j)),(N+p,N+q),(N+K+p,N+K+q),(N+2*K+p,N+2*K+q)]
        for (A,B),(C,D) in zip(L,L[1:]): T+=[[B,A,C],[B,C,D]]
    ism=lambda x:np.concatenate([x,x[u],x[u],x[u]]); a={k:ism(x) for k,x in h.a.items()}
    if 'ao' in a: a['ao'][N+K:]*=.6
    return H(v,np.concatenate([h.t,np.array(T)]),ism(h.w),a)
def feloszt(h):   # minden háromszög négyfelé (középpontos), utána enyhe simítás
    e=np.sort(np.concatenate([h.t[:,[0,1]],h.t[:,[1,2]],h.t[:,[2,0]]]),axis=1); u,ix=np.unique(e,axis=0,return_inverse=True); ix=ix.reshape(-1); n=len(h.v); m=len(h.t); a,b,c=h.t[:,0],h.t[:,1],h.t[:,2]; ab,bc,ca=n+ix[:m],n+ix[m:2*m],n+ix[2*m:]
    f=lambda x:np.concatenate([x,(x[u[:,0]]+x[u[:,1]])/2]); return H(f(h.v),np.concatenate([np.stack([a,ab,ca],1),np.stack([ab,b,bc],1),np.stack([ca,bc,c],1),np.stack([ab,bc,ca],1)]),f(h.w),{k:f(x) for k,x in h.a.items()})
def kifele(h,test,mn):   # a ruha sehol se menjen a test felszíne alá: test = (v,n) sűrű pontfelhő
    from scipy.spatial import cKDTree
    T=cKDTree(test[0]); d,i=T.query(h.v,k=6); w=1/np.maximum(d,1e-5); w/=w.sum(1,keepdims=True); p=(test[0][i]*w[...,None]).sum(1); n=(test[1][i]*w[...,None]).sum(1); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9); s=((h.v-p)*n).sum(1); m=np.broadcast_to(np.asarray(mn,float),s.shape); k=np.maximum(m-s,0); h.v=h.v+n*k[:,None]; return h
def resz(v,g,w=SULY): return hegeszt(H(v,harom(csoport(g)),w).tiszta(),2e-6)
