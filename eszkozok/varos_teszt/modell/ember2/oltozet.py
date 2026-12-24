from ruha import *
from scipy.spatial import cKDTree
def szak(v,A,B):   # vetület az A->B szakaszra: s (0..1), sugár, irány
    d=B-A; L=np.linalg.norm(d); d=d/L; s=((v-A)@d)/L; r=v-A-np.outer((v-A)@d,d); return s,np.linalg.norm(r,axis=1),r,d,L
def sima(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def test(v): 
    t=harom(csoport('body')); n=normal(v,t); u=np.unique(t); return v[u],n[u]
def karpar(h,P,o):  # hol tart a karon: a vállcsuklótól a könyökig 0..1, alkaron 1..2
    s,r,_,_,_=szak(h.v,P['felkar'+o],P['alkar'+o]); s2,_,_,_,_=szak(h.v,P['alkar'+o],P['kez'+o]); w=h.w[:,[CSONT.index(x+o) for x in('felkar','felkarx','alkar','alkarx','kez','ujj','ujjk','ujjv','huv','huvk')]].sum(1); return np.where(s2>0,1+s2,s),w
def labpar(h,P,o):
    s,r,_,_,_=szak(h.v,P['comb'+o],P['lab'+o]); s2,_,_,_,_=szak(h.v,P['lab'+o],P['fejLab'+o]); return np.where(s2>0,1+s2,s)
NYK={}   # testenként: a nyakgyűrű sugara és magassága szög szerint
def nyakgyuru(h,P,elol=.100,oldal=.074,hatul=.062,nth=48):   # a gyűrű vetülete adott (elöl mélyebb), a magassága a ruha felszínéből
    import trimesh
    m=trimesh.Trimesh(h.v,h.t,process=False); c=np.array([0,0,P['nyak'][2]-.002]); t=np.linspace(-np.pi,np.pi,nth,endpoint=False); cs=np.cos(t); r=np.where(cs>0,oldal+(elol-oldal)*np.clip(cs,0,1)**2,oldal+(hatul-oldal)*np.clip(-cs,0,1)**2); D=np.tile([0,-1.,0],(nth,1)); O=np.stack([np.sin(t)*r,np.full(nth,P['nyak'][1]+.045),c[2]+np.cos(t)*r],1); y=np.full(nth,np.nan)
    loc,ri,_=m.ray.intersects_location(O,D,multiple_hits=True)
    for q,i2 in zip(loc[:,1],ri):
        if q>P['nyak'][1]-.13: y[i2]=np.nanmax([y[i2],q])
    ok=~np.isnan(y); y=np.interp(np.arange(nth),np.where(ok)[0],y[ok],period=nth); f=np.fft.rfft(y); f[4:]=0; y=np.fft.irfft(f,nth); y=(y+y[(-np.arange(nth))%nth])/2; return c,t,r,y
def nyakm(h,P):   # >0 = a ruha része (a gyűrűn kívül)
    c,t,r,y=NYK['r']; th=np.arctan2(h.v[:,0],h.v[:,2]-c[2]); rv=np.hypot(h.v[:,0],h.v[:,2]-c[2]); rc=np.interp(th,t,r,period=2*np.pi); yc=np.interp(th,t,y,period=2*np.pi); f=(rv-rc)*.75+(yc-h.v[:,1])*.66; return np.where(h.v[:,1]>P['mellkas'][1]+.10,f,.3)
def gyuru(h,P,sz=.0085,nth=44):   # gallér: a gyűrűn ülő, sima bordás szegély
    from scipy.spatial import cKDTree
    c,t0,r0,y0=NYK['r']; t=np.linspace(0,2*np.pi,nth,endpoint=False); r=np.interp(t,t0,r0,period=2*np.pi); y=np.interp(t,t0,y0,period=2*np.pi); d=np.stack([np.sin(t),np.zeros(nth),np.cos(t)],1); from_=np.array([0,0,c[2]])+d*r[:,None]+np.array([0,1.,0])*y[:,None]
    q=h.v[(peremtav(h)>.012)&(h.v[:,1]>P['nyak'][1]-.16)]; T=cKDTree(q); _,ix=T.query(from_,k=6); le=q[ix].mean(1)-from_; le/=np.linalg.norm(le,axis=1,keepdims=True)
    for _ in range(10): le=(le+np.roll(le,1,0)+np.roll(le,-1,0))/3
    ti=np.roll(from_,-1,0)-np.roll(from_,1,0); ti/=np.linalg.norm(ti,axis=1,keepdims=True); le-=ti*(le*ti).sum(1,keepdims=True); le/=np.linalg.norm(le,axis=1,keepdims=True); n=np.cross(le,ti); n*=np.sign((n*(d+[0,.6,0])).sum(1,keepdims=True)); K=[]
    for a,k in((sz*1.05,.0006),(sz*.65,.0036),(0,.0046),(-sz*.75,.0034),(-sz*1.05,.0010),(-sz*.95,-.0030),(-sz*.2,-.0045)): K.append(from_+le*a+n*k)
    V=np.concatenate(K); m=len(K); Tt=[]
    for k in range(m-1):
        for j in range(nth): A,B=k*nth+j,k*nth+(j+1)%nth; Tt+=[[A,B,A+nth],[B,B+nth,A+nth]]
    Tt=np.array(Tt); N=np.concatenate([n]*m)
    if (normal(V,Tt)[nth:4*nth]*N[nth:4*nth]).sum(1).mean()<0: Tt=Tt[:,::-1]
    T2=cKDTree(h.v); dd,ii=T2.query(V,k=4); w=1/np.maximum(dd,1e-4); w/=w.sum(1,keepdims=True); W2=(h.w[ii]*w[...,None]).sum(1); u2=np.concatenate([np.full(nth,k/(m-1)) for k in range(m)]); return H(V,Tt,W2,{'reg':np.full(len(V),10.),'u':u2})
def domborit(h,P,y1,y2):   # a póló alja: vízszintes metszetben domború (nem süpped be a két comb közé)
    c=np.array([0,0,h.v[np.abs(h.v[:,1]-P['medence'][1])<.05,2].mean()]); kc=karcs(h); m=(h.v[:,1]<y2+.06)&(kc<.05); th=np.arctan2(h.v[:,0],h.v[:,2]-c[2]); r=np.hypot(h.v[:,0],h.v[:,2]-c[2]); nt=72; ys=np.arange(y1-.05,y2+.07,.012); R=np.zeros((len(ys),nt)); tt=(np.arange(nt)+.5)/nt*2*np.pi-np.pi
    from scipy.spatial import ConvexHull
    for i,y in enumerate(ys):
        q=m&(np.abs(h.v[:,1]-y)<.012); p=np.c_[h.v[q,0],h.v[q,2]-c[2]]
        if len(p)<8: R[i]=R[i-1]; continue
        hu=p[ConvexHull(p).vertices]; A=hu; B=np.roll(hu,-1,0)
        for k,a in enumerate(tt):
            d=np.array([np.sin(a),np.cos(a)]); e=B-A; de=d[0]*e[:,1]-d[1]*e[:,0]; s2=(A[:,0]*e[:,1]-A[:,1]*e[:,0])/np.where(np.abs(de)<1e-9,1e-9,de); u=(A[:,0]*d[1]-A[:,1]*d[0])/np.where(np.abs(de)<1e-9,1e-9,de); ok=(s2>0)&(u>=-.001)&(u<=1.001); R[i,k]=s2[ok].max() if ok.any() else R[i,k-1]
    from scipy.ndimage import gaussian_filter
    R=gaussian_filter(R,(1.5,1.2),mode=('nearest','wrap')); fi=np.clip((h.v[:,1]-ys[0])/.012,0,len(ys)-1.001); ti=((th+np.pi)/(2*np.pi)*nt-.5)%nt; i0=fi.astype(int); k0=ti.astype(int)%nt; a=fi-i0; b=ti-np.floor(ti); k1=(k0+1)%nt; cel=(R[i0,k0]*(1-a)+R[i0+1,k0]*a)*(1-b)+(R[i0,k1]*(1-a)+R[i0+1,k1]*a)*b; q=sima(y2+.05,y2-.02,h.v[:,1])*m; r2=np.maximum(r,cel); k=np.where(m,1+(r2/np.maximum(r,1e-6)-1)*q,1); h.v[:,0]*=k; h.v[:,2]=c[2]+(h.v[:,2]-c[2])*k; return h
def karcs(h): return h.w[:,[CSONT.index(x+o) for x in('felkar','felkarx','alkar','alkarx') for o in 'BJ']].sum(1)
def polo(v,P,k,ujj=.62,hossz=-.045,bo=.010,ujjbo=1.22,lagy=16,derekbo=.012,elol=.100):
    T=test(v); h=feloszt(resz(v,'helper-tights'))
    # csak a felsőtest + karok maradnak (tágan), utána formázás, a pontos vágás a legvégén
    kz=h.w[:,[CSONT.index(x+o) for x in('kez','ujj','ujjk','ujjv','huv','huvk') for o in 'BJ']].sum(1); h=vag(h,np.minimum(h.v[:,1]-(P['medence'][1]+hossz-.10),.3-kz)); h.v+=h.n()*bo; h.v=simit(h,lagy,.5)
    for o in 'BJ':
        s,w=karpar(h,P,o); A,B=P['felkar'+o],P['alkar'+o]; _,_,r,d,L=szak(h.v,A,B); q=sima(.10,ujj,s)*np.clip(w*1.6-.3,0,1); h.v=h.v+r*((ujjbo-1)*q)[:,None]; h.v[:,1]-=.008*q
    if hossz<0: h=domborit(h,P,P['medence'][1]+hossz,P['medence'][1]+.13)
    q=sima(P['mellkas'][1]+.04,P['medence'][1]+hossz,h.v[:,1])*(1-np.clip(karcs(h)*2,0,1)); c=np.array([0,0,h.v[np.abs(h.v[:,1]-P['medence'][1])<.05,2].mean()]); r=(h.v-c)*[1,0,1]; h.v+=r/np.maximum(np.linalg.norm(r,axis=1,keepdims=True),1e-6)*(derekbo*q)[:,None]
    h=kifele(h,T,.0070); h.v=simit(h,5,.4); h=kifele(h,T,.0050); NYK['r']=nyakgyuru(h,P,elol=elol,oldal=.086 if k=='ferfi' else .076)
    fk=np.full(len(h.v),9.); 
    for o in 'BJ': s,w=karpar(h,P,o); fk=np.where(w>.35,np.minimum(fk,(ujj-s)*np.linalg.norm(P['alkar'+o]-P['felkar'+o])),fk)
    fn=nyakm(h,P); fa=h.v[:,1]-(P['medence'][1]+hossz)-.010*np.cos(h.v[:,0]*9); h.a['f']=np.minimum(np.minimum(fk,fn),fa); h.a['szegely']=np.minimum(fk,fa); h=vag(h,h.a['f']); return h
def nadrag(v,P,k,hossz=.93,felso=.035,bo=.009,szar=1.12,lagy=12,egyenes=0.):
    T=test(v); h=feloszt(resz(v,'helper-tights')); kz=h.w[:,[CSONT.index(x+o) for x in('kez','ujj','ujjk','ujjv','huv','huvk','alkar','alkarx','felkar','felkarx') for o in 'BJ']].sum(1); h=vag(h,np.minimum(P['medence'][1]+felso+.08-h.v[:,1],.2-kz)); h.v+=h.n()*bo; h.v=simit(h,lagy,.5)
    for o,q0 in(('B',1),('J',-1)):
        jo=(h.v[:,0]*q0>0); s=labpar(h,P,o)
        for A,B,lo,hi in((P['comb'+o],P['lab'+o],-9,1),(P['lab'+o],P['fejLab'+o],1,9)):
            ss,rr,r,d,L=szak(h.v,A,B); m=jo&(s>=lo)&(s<hi); q=sima(.10,min(hossz,1.0),s); h.v[m]+=(r*((szar-1)*q)[:,None])[m]
            if egyenes: R=np.maximum(rr,1e-6); q2=sima(.70,1.30,s); h.v[m]+=(r/R[:,None]*np.maximum(egyenes-R*szar,0)[:,None]*q2[:,None])[m]
    h=kifele(h,T,.0060); h.v=simit(h,5,.4); h=kifele(h,T,.0040)
    s=np.where(h.v[:,0]>0,labpar(h,P,'B'),labpar(h,P,'J')); f=np.minimum(P['medence'][1]+felso-h.v[:,1],(hossz-s)*.4); h.v=h.v-h.n()*(.007*sima(P['medence'][1]-.060,P['medence'][1]-.020,h.v[:,1]))[:,None]; h.a['f']=f; h.a['szegely']=(hossz-s)*.4*1.05; h=vag(h,f); return h
def takar(h,f,be=.010,sav=.02):   # a bőr a ruha alatt befelé húzódik, hogy sose bukkanjon ki; f>0 = takart
    h.v=h.v-h.n()*(be*sima(-.004,sav,f))[:,None]; return h
def bor(v,P,ujj=.62,lab=None,kezdo=None):
    t=harom(csoport('body')); h=kezdo if kezdo is not None else H(v,t,SULY); n=normal(v,t); g=nyakm(h,P); f=np.where(v[:,1]>P['mellkas'][1]+.12,np.maximum(.035-g,v[:,1]-P['nyak'][1]),-1.); tk=np.where((f>-.5)&(v[:,1]<P['nyak'][1]+.02),g,0.)
    for o in 'BJ':
        s,w=karpar(h,P,o); m=(w>.35)&(s>.2); f=np.where(m,np.maximum(np.where(s<.5,-1,f),(s-ujj+.16)*.25),f); tk=np.where(m&(s>.3),(ujj-s)*.25,tk)
        if lab:
            s=labpar(h,P,o); q=1 if o=='B' else -1; m=(v[:,0]*q>0)&(w<.05)&(v[:,1]<P['medence'][1]-.1); f=np.where(m,np.minimum((s-lab[0]+.14)*.4,(lab[1]+.05-s)*.4),f); tk=np.where(m,np.maximum((lab[0]-s)*.4,(s-lab[1])*.4),tk)
    h.v=v-n*(.010*sima(-.003,.018,tk))[:,None]; h.a['n0']=n; return vag(h,f)
def zokni(v,P,tol=1.72,be=.0035):
    h=H(v,harom(csoport('body')),SULY); n=normal(v,h.t); h.v=v+n*be; f=np.full(len(v),-1.)
    for o,q in(('B',1),('J',-1)):
        s=labpar(H(v,h.t,SULY),P,o); m=(v[:,0]*q>0)&(v[:,1]<P['lab'+o][1]+.03); f=np.where(m,np.minimum((s-tol)*.4,(2.06-s)*.4),f)
    h.a['f']=f; h=vag(h,f); X=np.minimum(h.a['f'],.05); b=np.zeros(len(h.v)); b[np.unique(perem(h.t))]=1; h.v=simit(h,8,.5,b); return h
def cipo(v,P,o,R={'talp':8,'felso':4,'fuzo':9,'orr':8,'belso':13},nt=30,fuzo=True,hosszab=1.0,sz=1.0,orr=True,magas=0.):
    q=SULY[:,[CSONT.index('fejLab'+o),CSONT.index('labujj'+o)]].sum(1)*(np.arange(len(v))<13380); pt=v[(q>.6)&(v[:,1]<P['fejLab'+o][1]+.01)]; A=P['fejLab'+o]; e=P['labujj'+o]-A; e[1]=0; e/=np.linalg.norm(e); r=np.array([e[2],0,-e[0]])   # e: előre, r: oldalra
    f=(pt-A)@e; s=(pt-A)@r; f0,f1=f.min()-.010,f.max()+.014*hosszab; L=f1-f0; ka=.6 if o=='B' else -.6
    # a talp körvonala: a láb legszélesebb pontjai szerint, kerek orr és sarok
    def szel(t,old):   # t: 0 sarok .. 1 orr
        m=np.abs((f-f0)/L-t)<.07; s0=s[m]; b=(s0.max() if old>0 else -s0.min()) if len(s0) else 0; return b
    T=np.linspace(.12,.90,14); bal=np.array([szel(t,1) for t in T])*sz+.007; jobb=np.array([szel(t,-1) for t in T])*sz+.007
    kz=lambda t:np.interp(t,T,(bal-jobb)/2); fel=lambda t:np.interp(t,T,(bal+jobb)/2)
    th=np.linspace(0,2*np.pi,nt,endpoint=False)   # 0 = orr, pi = sarok
    c=np.cos(th); si=np.sin(th); t=.5+.5*np.sign(c)*np.abs(c)**.80; keret=np.abs(si)**.62; Of=f0+t*L; Os=kz(np.clip(t,.12,.9))+np.sign(si)*fel(np.clip(t,.12,.90))*keret
    O=np.stack([Of,Os],1); O=(O+np.roll(O,1,0)*.5+np.roll(O,-1,0)*.5)/2
    # gallér: ellipszis a boka körül
    by=P['fejLab'+o][1]; ny=.040*L/.25+by*.55+magas; bk=np.linalg.norm((P['lab'+o]-A)[[0,2]]); m2=(q>.02)&(np.abs(v[:,1]-ny)<.012); B=v[m2] if m2.sum()>6 else pt; cf=((B-A)@e); cs2=((B-A)@r); C=np.stack([(cf.max()+cf.min())/2+c*((cf.max()-cf.min())/2+.009),(cs2.max()+cs2.min())/2+si*((cs2.max()-cs2.min())/2+.008)],1)
    elore=np.clip(c,0,1)**1.5; G=[];reg=[];u=[]
    def gy(xy,y,rg,uu=0.): G.append(np.stack([xy[:,0],np.broadcast_to(y,(nt,)),xy[:,1]],1)); reg.append(np.broadcast_to(rg,(nt,)).astype(float)); u.append(np.broadcast_to(uu,(nt,)).astype(float))
    kp=np.array([(f0+f1)/2,0.]); orrem=.010*np.clip((t-.80)/.2,0,1)**2; sark=.0
    gy(kp+(O-kp)*.93,.0008+orrem,R['talp']); gy(kp+(O-kp)*1.0,.006+orrem,R['talp']); gy(kp+(O-kp)*1.028,.015+orrem*.8,R['talp']); gy(kp+(O-kp)*1.020,.0245+orrem*.5,R['talp']); gy(kp+(O-kp)*.985,.0262+orrem*.5,R['talp'])
    y0=.0262; S=[.03,.10,.20,.33,.47,.62,.77,.90,1.0]; OO=kp+(O-kp)*.975; yC=ny+.014*elore
    for k in S:
        a=k**(1.35+.75*elore); b=1-(1-k)**(1.75+.35*elore); xy=OO+(C-OO)*a[:,None]; y=y0+orrem*.4*(1-k)+(yC-y0)*b; ork=(np.abs(np.sin(th))<.86)&(c>0)&(a<.16)&orr
        gy(xy,y,np.where(ork,R['orr'],R['felso']),k)
    k1=G[-1]; ko=C.mean(0); gy(ko+(C-ko)*1.03,yC+.0045,R['felso'],1.); gy(ko+(C-ko)*.96,yC+.0060,R['felso'],1.); gy(ko+(C-ko)*.90,yC+.001,R['belso'],1.); gy(ko+(C-ko)*.86,yC-.020,R['belso'],1.)
    X=np.concatenate(G); reg=np.concatenate(reg); u=np.concatenate(u); Tt=[]
    for k in range(len(G)-1):
        for j in range(nt):
            a,b=k*nt+j,k*nt+(j+1)%nt; Tt+=[[a,b,a+nt],[b,b+nt,a+nt]]
    X=np.concatenate([X,[[kp[0],.0008,kp[1]]]]); reg=np.append(reg,R['talp']); u=np.append(u,0); z=len(X)-1; Tt+=[[(j+1)%nt,j,z] for j in range(nt)]
    if fuzo:   # fűzők: keresztben ülő kis szalagok a lábfejen
        for k in np.linspace(.40,.90,5):
            oszl=[(-3,-1.),(-1.5,-.5),(0,0.),(1.5,.5),(3,1.)]; ps=[]
            for d,_ in oszl:
                j=d%nt; j0=int(np.floor(j))%nt; w=j-np.floor(j); kk=np.interp(k,S,np.arange(len(S)))+5; k0=int(kk); wk=kk-k0; g=lambda K:X[K*nt+j0]*(1-w)+X[K*nt+(j0+1)%nt]*w; ps.append(g(k0)*(1-wk)+g(min(k0+1,5+len(S)-1))*wk)
            ps=np.array(ps); ps[:,1]+=.0035; ps[[0,-1],1]-=.0030; n0=len(X); ir=np.array([1.,-.45,0]); ir/=np.linalg.norm(ir); fel2=np.array([.45,1.,0]); fel2/=np.linalg.norm(fel2); w=.0030
            for p in ps: X=np.concatenate([X,[p-ir*w,p+fel2*.0016,p+ir*w]])
            for a in range(4):
                for b in range(2): i=n0+a*3+b; Tt+=[[i,i+3,i+1],[i+1,i+3,i+4]]
            reg=np.append(reg,[R['fuzo']]*15); u=np.append(u,[0.]*15)
    v2=np.array([A[0],0,A[2]])+X[:,[0]]*e+X[:,[2]]*r+X[:,[1]]*np.array([0,1.,0]); Tt=np.array(Tt)
    # körüljárás ellenőrzése: kifelé nézzen
    n=normal(v2,Tt); kk=np.array([A[0],.04,A[2]])+e*(f0+f1)/2; d=((v2-kk)*n).sum(1)[:len(G)*nt]; 
    if np.median(d[nt*2:nt*9])<0: Tt=Tt[:,::-1]
    w=np.zeros((len(v2),len(CSONT))); fz=(P['labujj'+o]-A)@e; wl=sima(-.030,.030,X[:,0]-fz)*(1-sima(.05,.09,X[:,1])*.5); w[:,CSONT.index('labujj'+o)]=wl; w[:,CSONT.index('fejLab'+o)]=1-wl
    return H(v2,Tt,w,{'reg':reg,'u':u})
