# MakeHuman (CC0) alapháló betöltése, célformák alkalmazása
import json, os, functools
import numpy as np
D='/home/claude/makehumancommunity/makehuman/makehuman/data/'
def obj(path):
    V=[];F=[];G=[];g=None;VT=[];FT=[]
    for l in open(path):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '): VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '): g=l.split()[1]
        elif l.startswith('f '):
            t=[p.split('/') for p in l.split()[1:]]
            F.append([int(p[0])-1 for p in t]); FT.append([int(p[1])-1 if len(p)>1 and p[1] else -1 for p in t]); G.append(g)
    return np.array(V),F,G,np.array(VT),FT
V0,F0,G0,VT0,FT0=obj(D+'3dobjs/base.obj')
@functools.lru_cache(None)
def target(n):
    d=np.zeros_like(V0)
    for l in open(D+'targets/'+n+'.target'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split(); d[int(a[0])]=[float(a[1]),float(a[2]),float(a[3])]
    return d
def test(ts):
    v=V0.copy()
    for n,w in ts.items():
        if w: v=v+target(n)*w
    return v
W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
RIG=json.load(open(D+'rigs/default.mhskel'))
def izulet(v,nev):   # csont feje/vége: a joint-kockák közepe
    return np.mean([v[i] for i in RIG['joints'][nev]],axis=0)
def csoport(g): return [f for f,k in zip(F0,G0) if k==g]
def harom(F):
    T=[]
    for f in F:
        T.append(f[:3]); 
        if len(f)==4: T.append([f[0],f[2],f[3]])
    return np.array(T,dtype=np.int64)
def normal(v,t):
    n=np.zeros_like(v); a=v[t[:,1]]-v[t[:,0]]; b=v[t[:,2]]-v[t[:,0]]; c=np.cross(a,b)
    for k in range(3): np.add.at(n,t[:,k],c)
    l=np.linalg.norm(n,axis=1,keepdims=True); return n/np.maximum(l,1e-12)
def ment(nev,v,t,szin,n=None):
    os.makedirs('/tmp/mh/ki',exist_ok=True); t=np.asarray(t); u,ix=np.unique(t,return_inverse=True); 
    if n is None: n=normal(v,t)
    szin=np.broadcast_to(np.asarray(szin,float),v.shape)
    with open('/tmp/mh/ki/'+nev,'wb') as f:
        f.write(np.array([len(u),t.size],np.uint32).tobytes()); f.write(v[u].astype(np.float32).tobytes()); f.write(n[u].astype(np.float32).tobytes()); f.write(szin[u].astype(np.float32).tobytes()); f.write(ix.reshape(-1).astype(np.uint32).tobytes())
