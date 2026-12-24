# haj: egymásra boruló, domború tincsek a fejbőr mentén; a hajvonal sima görbe
from oltozet import *
import trimesh
from scipy.interpolate import RectBivariateSpline
RK=lambda s:np.random.default_rng(s)
EAR=(np.abs(target('ears/l-ear-scale-incr'))+np.abs(target('ears/r-ear-scale-incr'))+np.abs(target('ears/l-ear-trans-backward'))+np.abs(target('ears/r-ear-trans-backward'))).sum(1)>.004
FULKEV=[.55]
class Fej:
    def __init__(s,v,P,k):
        t=harom(csoport('body')); jo=(fejsuly[t].min(1)>.25); s.v=v; s.P=P; h=H(v,t[jo],SULY,{'ful':EAR.astype(float)}).tiszta()
        # fülek nélküli, sima koponya
        ful=h.a['ful']>.5; X=h.v.copy(); M=szomszed(h.t,len(X))
        # a fül helyén a koponya íve folytatódik (vékonylemez-kitöltés; a sima átlagolás belapítaná, és a haj a bőr alá kerülne)
        import scipy.sparse as sp_, scipy.sparse.linalg as sl_
        Xh=X.copy()
        for _ in range(400): Y=M@Xh; Xh[ful]=Y[ful]
        Lp=sp_.eye(len(X))-sp_.csr_matrix(M); B=(Lp.T@Lp).tocsr(); fi=np.where(ful)[0]; bi=np.where(~ful)[0]; X[fi]=np.stack([sl_.spsolve(B[fi][:,fi].tocsc(),-(B[fi][:,bi]@X[bi][:,j])) for j in range(3)],1); X[fi]=X[fi]*FULKEV[0]+Xh[fi]*(1-FULKEV[0])
        sk=H(X,h.t,h.w); sk.v=simit(sk,3,.5); s.sk=sk
        s.sz=np.array([v[np.unique(harom(csoport(g)))].mean(0) for g in('helper-l-eye','helper-r-eye')]); fy=v[EAR]; s.fulB=fy[fy[:,0]>0].mean(0); s.fulT=fy[:,1].max(); s.fulA=fy[:,1].min()
        top=v[np.unique(harom(csoport('body'))),1].max(); s.top=top; s.c=np.array([0,s.fulB[1]+.018,(sk.v[:,2].max()+sk.v[:,2].min())/2-.004]); s.R=top-s.c[1]
        # sugár-térkép: r(a,e)
        A=np.linspace(-np.pi,np.pi,97); Ee=np.linspace(-1.35,np.pi/2,60); m=trimesh.Trimesh(sk.v,sk.t,process=False); D=np.array([[s.ir(a,e) for e in Ee] for a in A]).reshape(-1,3)
        loc,ri,_=m.ray.intersects_location(np.tile(s.c,(len(D),1)),D,multiple_hits=True); r=np.full(len(D),np.nan); d=np.linalg.norm(loc-s.c,axis=1); 
        for q,i in zip(d,ri): r[i]=np.nanmax([r[i],q])
        r=r.reshape(97,60)
        for i in range(97):   # ahol nincs találat (nyak alatt), az utolsó jó érték folytatódik
            g=np.where(~np.isnan(r[i]))[0]; r[i]=np.interp(np.arange(60),g,r[i][g])
        from scipy.ndimage import gaussian_filter
        rr=gaussian_filter(np.concatenate([r[:-1],r[:-1],r],0),(1.0,1.0),mode='nearest')[96:96+97]; s.sp=RectBivariateSpline(A,Ee,rr,s=0)
    @staticmethod
    def ir(a,e): return np.array([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)])
    def r(s,a,e): a=(np.asarray(a)+np.pi)%(2*np.pi)-np.pi; return s.sp(a,np.clip(e,-1.35,np.pi/2),grid=False)
    def p(s,a,e,h=0.): a=np.asarray(a,float);e=np.asarray(e,float); D=np.stack([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)],-1); return s.c+D*(s.r(a,e)+h)[...,None]
    def ae(s,p): d=p-s.c; l=np.linalg.norm(d,axis=-1); return np.arctan2(d[...,0],d[...,2]),np.arcsin(np.clip(d[...,1]/l,-1,1)),l
G=np.pi/180
def vonal(kp):   # hajvonal: e(a) szimmetrikus, fokban megadott pontokból
    a=np.array([k[0] for k in kp],float); e=np.array([k[1] for k in kp],float)
    from scipy.interpolate import PchipInterpolator
    A=np.concatenate([-a[::-1][:-1],a]) if a[0]==0 else np.concatenate([-a[::-1],a]); E3=np.concatenate([e[::-1][:-1],e]) if a[0]==0 else np.concatenate([e[::-1],e]); f=PchipInterpolator(A*G,E3*G); return lambda x:f((np.asarray(x)+np.pi)%(2*np.pi)-np.pi)
def tincs(F,L,W,Hh,rng,nx=5,bulge=.30,sem=.0,gome=None,szal=None):
    """egy tincs: L = középvonal pontjai (n,3), W = szélesség, N = kifelé mutató irány"""
    L=np.asarray(L); n=len(L); T=np.gradient(L,axis=0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9); N=(L-F.c)*np.array([1,1,1.]) if gome is None else gome(L); N=N-T*(N*T).sum(1,keepdims=True); N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); S=np.cross(T,N); x=np.linspace(-1,1,nx); V=[];uu=[];vv=[]
    for i in range(n):
        w=W[i]/2; V.append(L[i]+S[i]*(x*w)[:,None]+N[i]*((-(x**2))*bulge*W[i]-sem*np.abs(x)*0)[:,None]); uu.append(x*.5+.5); vv.append(np.full(nx,i/(n-1)))
    V=np.concatenate(V); Tt=[]
    for i in range(n-1):
        for j in range(nx-1): a=i*nx+j; Tt+=[[a,a+1,a+nx],[a+1,a+nx+1,a+nx]]
    Tt=np.array(Tt); nn=normal(V,Tt); 
    if ((nn*np.repeat(N,nx,0)).sum(1)).mean()<0: Tt=Tt[:,::-1]
    return V,Tt,np.concatenate(uu),np.concatenate(vv)
JIT=[1.]
def sor(F,n,a0,a1,kezd,veg,h,w,rng,seg=9,iv=0.,jit=.5,bulge=.30,ta=(.55,1.,.10),zart=False,vegj=.10,hj=.15,nx=5):
    """egy sor tincs. kezd/veg: a->(a,e) gömbi pontok; h=(tő,közép,vég) magasság a fejbőr fölött (m); w = szélesség (m)"""
    O=[]
    for i in range(n):
        a=a0+(a1-a0)*((i+.5)/n if zart else i/max(n-1,1)); a+=(rng.random()-.5)*jit*JIT[0]*(a1-a0)/n; A,E1=kezd(a); B,E3=veg(a); q=np.linspace(0,1+ (rng.random()-.5)*2*vegj,seg); d0=F.ir(A,E1); d1=F.ir(B,E3); om=np.arccos(np.clip(d0@d1,-1,1)); k=(np.sin((1-q)*om)[:,None]*d0+np.sin(q*om)[:,None]*d1)/np.sin(om) if om>1e-4 else np.tile(d0,(seg,1))
        old=np.cross(d0,d1); old/=max(np.linalg.norm(old),1e-9); k=k+old*(iv*np.sin(q*np.pi)*om)[:,None]; k/=np.linalg.norm(k,axis=1,keepdims=True); aa=np.arctan2(k[:,0],k[:,2]); ee=np.arcsin(np.clip(k[:,1],-1,1)); hs=1+(rng.random()-.5)*2*hj; qq=np.linspace(0,1,seg); hh=((1-qq)*(1-2*qq)*h[0]+4*qq*(1-qq)*h[1]+qq*(2*qq-1)*h[2])*hs; L=F.p(aa,ee,hh); ww=w*(1+(rng.random()-.5)*.35)*np.interp(qq,[0,.22,.55,.82,1],[ta[0],1.,ta[1],.62*ta[1]+.2*ta[2],ta[2]])
        O.append(tincs(F,L,ww,None,rng,nx=nx,bulge=bulge)+(rng.random(),))
    return O
def szabad(F,P0,seg,W0,rng,jit=0.):   # szabadon lógó tincs: megadott térbeli pontokon át (Catmull–Rom)
    P0=np.asarray(P0,float); P0=P0+(rng.random(P0.shape)-.5)*2*jit; from_=np.concatenate([[2*P0[0]-P0[1]],P0,[2*P0[-1]-P0[-2]]]); q=np.linspace(0,len(P0)-1-1e-6,seg); O=[]
    for x in q:
        i=int(x); t=x-i; a,b,c,d=from_[i:i+4]; O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return np.array(O)
def halo(O,F,reg=3,ketold=False,sima_n=.55,w='fej'):
    V=[];T=[];U=[];Q=[];S=[];N=[];o=0
    for v,t,u,q,s in O:
        n=normal(v,t); g=v-F.c; g/=np.linalg.norm(g,axis=1,keepdims=True); n=n*(1-sima_n)+g*sima_n; n/=np.linalg.norm(n,axis=1,keepdims=True); V.append(v);T.append(t+o);U.append(u);Q.append(q);S.append(np.full(len(v),s));N.append(n); o+=len(v)
        if ketold: V.append(v-n*.0012);T.append(t[:,::-1]+o);U.append(u);Q.append(q);S.append(np.full(len(v),s));N.append(-n*.3+n*.0); N[-1]/=np.linalg.norm(N[-1],axis=1,keepdims=True); o+=len(v)
    V=np.concatenate(V); W=np.zeros((len(V),len(CSONT))); W[:,CSONT.index(w)]=1
    return H(V,np.concatenate(T),W,{'reg':np.full(len(V),float(reg)),'u':np.concatenate(U),'q':np.concatenate(Q),'s':np.concatenate(S),'nn':np.concatenate(N)})
def sapkaalap(F,hv,h=.006,be=.0,alap=.0032):   # a tincsek alatti sima hajréteg, pontos hajvonallal
    k=feloszt(F.sk); a,e,l=F.ae(k.v); f=(e-hv(a)); k.a={'f':f}; k=vag(k,f-be); a,e,l=F.ae(k.v); f=np.clip((e-hv(a)-be)/(14*G),0,1); n=k.n(); k.v=k.v+n*(alap+h*f*(2-f))[:,None]; N=len(k.v); k.w[:]=0; k.w[:,CSONT.index('fej')]=1; k.a={'reg':np.full(N,3.),'u':(a/(2*np.pi)*9)%1,'q':np.clip(1-f,0,1)*.4,'s':np.full(N,.35),'nn':n}; return k
