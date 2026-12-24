# HAJ – sok vékony, egymásra boruló hajlap, a haj természetes növésiránya szerint (örvény, választék, hátrafésülés).
# A szálakat, a szálas végeket és a lágy hajvonalat az árnyaló rajzolja (ember.js), itt csak a lapok helye készül.
from haj import *
RITKIT=[None]
HV_FIU=[(0,42),(20,42),(38,38),(52,27),(62,12),(70,-3),(78,-12),(84,-2),(91,6),(104,7),(115,1),(126,-13),(142,-30),(160,-38),(180,-41)]
HV_LANY=[(0,44),(22,43),(42,37),(56,25),(66,10),(75,-4),(82,-8),(89,3),(98,14),(112,10),(124,-10),(140,-31),(160,-40),(180,-43)]
HV_FERFI=[(0,43),(16,43),(34,42),(47,34),(57,19),(67,1),(76,-11),(83,-1),(91,7),(104,8),(115,2),(126,-11),(142,-27),(160,-35),(180,-38)]
HV_NO=[(0,49),(16,48),(32,43),(46,35),(57,24),(67,9),(76,-4),(83,-8),(89,3),(98,14),(112,10),(124,-10),(140,-31),(160,-40),(180,-43)]
nm=lambda x:x/max(np.linalg.norm(x),1e-9)
def el(d,C): return nm(d*(C@d)-C)            # C ponttól elfelé mutató irány a gömbön
def forg(t,d,x): return t*np.cos(x)+np.cross(d,t)*np.sin(x)
def le_(d): return nm(d*d[1]-np.array([0,1.,0]))   # lefelé
def ol(d): return nm(np.cross(np.array([0,1.,0]),d))  # vízszintesen, a figura bal keze felé
ssz=lambda a,b,x:float(np.clip((x-a)/(b-a),0,1))**2*(3-2*float(np.clip((x-a)/(b-a),0,1)))
def alap(F,hv,vast,lod=0):   # rövid, szálas alaphaj a fejbőrön: alatta sehol nem látszik a bőr
    k=feloszt(F.sk); a,e,l=F.ae(k.v); f=(e-hv(a)); k.a={'f':f}; k=vag(k,f); a,e,l=F.ae(k.v); g=np.clip((e-hv(a))/(14*G),0,1); n=k.n(); h=np.array([vast(F.ir(A,E_)) for A,E_ in zip(a,e)]); k.v=k.v+n*(.0022+h*g*(2-g))[:,None]; N=len(k.v); k.w[:]=0; k.w[:,CSONT.index('fej')]=1; k.a={'reg':np.full(N,3.),'u':(a/(2*np.pi)*9)%1,'q':1-g,'s':np.zeros(N),'nn':nm2(n*.4+(k.v-F.c)/np.linalg.norm(k.v-F.c,axis=1,keepdims=True)*.6)}
    # a körbeérő koordináta varratánál ne csússzon össze a szálrajz
    u=k.a['u']; t=k.t; du=np.abs(u[t]-u[np.roll(t,1,1)]).max(1); k.t=np.concatenate([t[du<.5],t[du>=.5]]); return RITKIT[0](k,[1100,380][lod],nw=.3,extra=(('q',.5),)) if RITKIT[0] else k
nm2=lambda x:x/np.maximum(np.linalg.norm(x,axis=1,keepdims=True),1e-9)
def pontok(F,hv,n,rng,szur=None,margo=0.):   # egyenletes tövek a hajas fejbőrön
    O=[]; N=int(n*2.6); 
    for i in range(N):
        y=1-2*(i+.5)/N; r=np.sqrt(1-y*y); t=i*2.39996+.7; d=nm(np.array([r*np.sin(t),y,r*np.cos(t)])+(rng.random(3)-.5)*.09); a,e=np.arctan2(d[0],d[2]),np.arcsin(d[1])
        if e<float(hv(a))+margo*G: continue
        if szur and not szur(d,a,e,rng): continue
        O.append(d)
    return O
def lap_(F,L,W,rng,nx,bulge,q0=0.,q1=1.,N=None,csav=0.):   # egy hajlap a középvonala mentén; q0..q1: az árnyalónak adott hosszkoordináta
    L=np.asarray(L); n=len(L); T=nm2(np.gradient(L,axis=0)); N=nm2(L-F.c) if N is None else nm2(N(L) if callable(N) else N); N=nm2(N-T*(N*T).sum(1,keepdims=True)); S=np.cross(T,N); qq=np.linspace(0,1,n); x=np.linspace(-1,1,nx); V=[]
    for i in range(n):
        c=np.cos(csav*(qq[i]-.3)); s=np.sin(csav*(qq[i]-.3)); Si=S[i]*c+N[i]*s; Ni=N[i]*c-S[i]*s; w=W[i]/2; V.append(L[i]+Si*(x*w)[:,None]-Ni*((x**2)*bulge*W[i])[:,None])
    V=np.concatenate(V); Tt=[]
    for i in range(n-1):
        for j in range(nx-1): a=i*nx+j; Tt+=[[a,a+1,a+nx],[a+1,a+nx+1,a+nx]]
    Tt=np.array(Tt); nn=normal(V,Tt)
    if ((nn*np.repeat(N,nx,0)).sum(1)).mean()<0: Tt=Tt[:,::-1]
    return V,Tt,np.tile(x*.5+.5,n),np.repeat(q0+(q1-q0)*qq,nx),.06+.94*rng.random()
def novel(F,d,irany,hossz,vast,seg,rng,emel=(.42,.60)):   # a tőből kiindulva a növésirány mentén halad
    P=[]; q=np.linspace(0,1,seg); ds=hossz/(seg-1); h0=1+(rng.random()-.5)*.35
    for i in range(seg):
        a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); r=float(F.r(a,e)); h=.0030+vast(d)*h0*(emel[0]+emel[1]*np.sin(min(1.,q[i]*1.12)*np.pi*.60)); P.append(F.c+d*(r+h)); t=irany(d,q[i]); d=nm(d+t*ds/r)
    return np.array(P)
def mezo(F,hv,n,rng,irany,hossz,vast,W,seg,nx,szur=None,bulge=.10,q1=1.,q0=0.,margo=1.0,prof=(.62,1.,1.,.92),emel=(.42,.60)):
    O=[]
    for d in pontok(F,hv,n,rng,szur,margo):
        k=(rng.random()-.5)*.30; f=(lambda d,q,k=k:forg(irany(d,q),d,k)); L=novel(F,d,f,hossz(d)*(1+(rng.random()-.5)*.36),vast,seg,rng,emel); w=W*(1+(rng.random()-.5)*.5)*np.interp(np.linspace(0,1,seg),[0,.25,.65,1],prof); O.append(lap_(F,L,w,rng,nx,bulge,q0,q1))
    return O
def halo(O,F,csont='fej',sima_n=.80,suly=None,kozep=None):
    V=[];T=[];U=[];Q=[];S=[];N=[];o=0; C=F.c if kozep is None else kozep
    for v,t,u,q,s in O: n=normal(v,t); g=nm2(v-C) if not callable(C) else nm2(C(v)); V.append(v);T.append(t+o);U.append(u);Q.append(q);S.append(np.full(len(v),s));N.append(nm2(n*(1-sima_n)+g*sima_n)); o+=len(v)
    V=np.concatenate(V); W=np.zeros((len(V),len(CSONT))); W[:,CSONT.index(csont)]=1; h=H(V,np.concatenate(T),W,{'reg':np.full(len(V),3.),'u':np.concatenate(U),'q':np.concatenate(Q),'s':np.concatenate(S),'nn':np.concatenate(N)})
    if suly is not None: k=suly(h); h.w[:]=0; h.w[:,CSONT.index(csont)]=1-k[0]; h.w[:,CSONT.index(k[1])]+=k[0]
    return h
LD=lambda lod,a,b:a if lod==0 else b
def fiu(F,lod=0):   # rövid, felül hosszabb, oldalra fésült frufruval
    r=RK(4); hv=vonal(HV_FIU); C=F.ir(np.pi-.18,64*G); k=F.R/.125
    def irany(d,q):
        a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); th=np.arccos(np.clip(C@d,-1,1)); t=forg(el(d,C),d,.60*np.exp(-th/.45)); el_=ssz(112*G,58*G,abs(a))*ssz(16*G,42*G,e); t=nm(t+ol(d)*.95*el_); o=ssz(52*G,74*G,abs(a))*ssz(50*G,28*G,e); return nm(t*(1-o)+nm(le_(d)+ol(d)*np.sign(a)*.22)*o)
    def vast(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); return k*(.0026+.0046*ssz(0,20,f)+.0088*ssz(14,50,f)*ssz(20*G,58*G,e)+.0030*ssz(64*G,14*G,abs(a))*ssz(38*G,58*G,e))
    def hossz(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); fr=ssz(82*G,50*G,abs(a)); return k*((.024+.018*ssz(0,26,f)+.014*ssz(24,60,f))*(1-fr)+(.030+.024*ssz(0,28,f))*fr)
    O=mezo(F,hv,LD(lod,480,170),r,irany,hossz,vast,k*LD(lod,.0118,.0205),LD(lod,6,4),2,margo=.2,q0=.22,emel=(.40,.66),prof=(.7,1.,1.,.85))
    return ossze([alap(F,hv,lambda d:vast(d)*.50,lod),halo(O,F,sima_n=.86)])
def ferfi(F,lod=0):   # rövid oldal, felül választékkal oldalra és kicsit hátra fésülve
    r=RK(9); hv=vonal(HV_FERFI); C=F.ir(np.pi-.16,62*G); va=-30*G; k=F.R/.125
    def irany(d,q):
        a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); th=np.arccos(np.clip(C@d,-1,1)); t=forg(el(d,C),d,.55*np.exp(-th/.40)); vx=np.sin(va)*np.cos(max(e,40*G)); fel=ssz(26*G,44*G,e)*ssz(150*G,95*G,abs(a)); jobb=ssz(vx+.03,vx-.03,d[0]); hat=nm(d*d[2]-np.array([0,0,1.])); t2=nm(ol(d)*(.85*(1-jobb)-.55*jobb)+hat*(.62*(1-jobb)+.25*jobb)+le_(d)*(.18+.5*jobb)); t=nm(t*(1-fel)+t2*fel); o=ssz(50*G,68*G,abs(a))*ssz(46*G,26*G,e); return nm(t*(1-o)+nm(le_(d)+hat*.45*ssz(150*G,110*G,abs(a)))*o)
    def vast(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); el_=ssz(84*G,20*G,abs(a))*ssz(40*G,54*G,e); return k*(.0018+.0032*ssz(0,22,f)+.0125*ssz(18,48,f)*ssz(24*G,56*G,e)+.0095*el_*ssz(90*G,66*G,e))
    def hossz(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); return k*(.017+.011*ssz(0,24,f)+.044*ssz(18,42,f)*ssz(24*G,48*G,e)+.018*ssz(80*G,40*G,abs(a))*ssz(38*G,46*G,e))
    O=mezo(F,hv,LD(lod,520,180),r,irany,hossz,vast,k*LD(lod,.0112,.0200),LD(lod,6,4),2,margo=.2,q0=.22,emel=(.42,.62),prof=(.7,1.,1.,.85))
    return ossze([alap(F,hv,lambda d:vast(d)*.52,lod),halo(O,F,sima_n=.86)])
def hatra(F,hv,T,r,lod,n,vast,hely=lambda d:True):   # kötéspont felé fésült haj
    D=F.ir(*T); O=[]; seg=LD(lod,8,5); nx=LD(lod,3,2)
    for d in pontok(F,hv,n,r,None,.4):
        a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); om=np.arccos(np.clip(D@d,-1,1))
        if om<9*G or not hely(d) or (e>float(hv(a))+30*G and r.random()<.45): continue
        k=(r.random()-.5)*.16; ho=om*(.99+.03*r.random()); P=[]; q=np.linspace(0,1,seg); h0=1+(r.random()-.5)*.45; e_=nm(d*0+D-d*(D@d)); e_=forg(e_,d,k)
        for i in range(seg):
            x=q[i]*ho; dd=nm(d*np.cos(x)+e_*np.sin(x)); dd=nm(dd*(1-q[i]**2)+D*(q[i]**2)+np.array([0,-.05*np.sin(q[i]*np.pi)*ssz(20*G,70*G,abs(abs(a)-90*G))*0,0])); aa,ee=np.arctan2(dd[0],dd[2]),np.arcsin(np.clip(dd[1],-1,1)); P.append(F.c+dd*(float(F.r(aa,ee))+.0028+vast(dd)*h0*(.55+.45*np.sin(q[i]*np.pi))+.006*q[i]**6))
        w=LD(lod,.0210,.0330)*(1+(r.random()-.5)*.4)*np.interp(q,[0,.2,.6,.9,1],[.62,1,.95,.55,.40]); O.append(lap_(F,np.array(P),w,r,nx,.08,0.,.60))
    return O
def gumi(p,ir,R,r2,n=14,m=6,reg=10,csont='fej'):   # hajgumi: gyűrű
    ir=ir/np.linalg.norm(ir); a=np.cross(ir,[0,1.,.1]); a/=np.linalg.norm(a); b=np.cross(ir,a); V=[];T=[];N=[]
    for i in range(n):
        t=2*np.pi*i/n; c=a*np.cos(t)+b*np.sin(t); rr=r2*(1+.14*np.cos(t*5))
        for j in range(m): q=2*np.pi*j/m; nn=c*np.cos(q)+ir*np.sin(q); V.append(p+c*R+nn*rr); N.append(nn)
    for i in range(n):
        for j in range(m): A,B,C,D=i*m+j,i*m+(j+1)%m,((i+1)%n)*m+j,((i+1)%n)*m+(j+1)%m; T+=[[A,C,B],[B,C,D]]
    V=np.array(V);T=np.array(T);N=np.array(N)
    if ((normal(V,T)*N).sum(1)).mean()<0: T=T[:,::-1]
    w=np.zeros((len(V),len(CSONT))); w[:,CSONT.index(csont)]=1; k=len(V); return H(V,T,w,{'reg':np.full(k,float(reg)),'u':np.zeros(k),'q':np.full(k,.6),'s':np.full(k,.5),'nn':N})
def oldaltincs(F,r,lod,L4,w=.012,n=3,szor=.004):   # a fül előtt kiszabadult vékony tincsek
    O=[]; S=LD(lod,8,5)
    for q in(1,-1):
        for i in range(LD(lod,n,1)):
            P=[F.p(q*a*G,e*G,h)+np.array([0,dy,0]) for a,e,h,dy in L4]; L=szabad(F,P,S,None,r,szor); O.append(lap_(F,L,w*(1.7 if lod else 1)*np.interp(np.linspace(0,1,S),[0,.3,.7,1],[.7,1,.9,.6]),r,LD(lod,3,2),.10))
    return O
def lany(F,lod=0):   # lófarok, oldalra fésült könnyű frufru
    r=RK(12); hv=vonal(HV_LANY); T=(np.pi,36*G); D=F.ir(*T)
    def vast(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); return .0028+.0060*ssz(0,24,f)+.0050*ssz(30*G,70*G,e)
    O=hatra(F,hv,T,r,lod,LD(lod,280,150),vast)
    # frufru: a fejtető felől a homlokra, oldalra ívelve
    for i in range(LD(lod,46,18)):
        a0=(-26+58*r.random())*G; b=(-54+104*((i+r.random())/LD(lod,46,18)))*G; h=.010+.006*r.random(); P=[F.p(a0*.8+.06,72*G,.012),F.p(a0*.6+b*.35+.05,60*G,h+.006),F.p(b*.86+.06,46*G,h+.005),F.p(b*1.02+.10*np.sign(b+.05),(33-5*abs(b))*G,h),F.p(b*1.10+.20*np.sign(b+.05),(22-9*abs(b)+4*r.random())*G,h-.004)]; S=LD(lod,7,5); L=szabad(F,P,S,None,r,.0015); O.append(lap_(F,L,LD(lod,.0190,.0300)*np.interp(np.linspace(0,1,S),[0,.25,.7,1],[.6,1,1,.9]),r,LD(lod,3,2),.10))
    O+=oldaltincs(F,r,lod,[(63,27,.011,0),(69,10,.013,0),(73,-8,.012,0),(72,-24,.012,-.004)],.0110)
    fej=halo(O,F); al=alap(F,hv,lambda d:vast(d)*.5,lod); t0=F.p(*T,.018); ki=F.ir(np.pi,26*G); g=gumi(t0+ki*.006,ki,.0155,.0085,n=14 if lod==0 else 8,m=6 if lod==0 else 4); O2=[]; s=t0+ki*.012; hossz=.235; S=LD(lod,11,6)
    for m,(db,R,w) in enumerate(LD(lod,((16,.026,.026),(12,.016,.026),(7,.006,.026)),((7,.026,.040),(5,.012,.040)))):
        for i in range(db):
            t=2*np.pi*(i+.5*r.random())/db; c=np.array([np.cos(t),np.sin(t)]); l=hossz*(1+.22*(r.random()-.6)); hul=.0045*(r.random()-.3); P=[s+[c[0]*.010,c[1]*.009,0],s+[c[0]*R*1.05,c[1]*R*.8+.013,-.036],s+[c[0]*R*1.2+hul,-.30*l+c[1]*R*.45,-.056-c[1]*R*.75],s+[c[0]*R*1.05-hul,-.62*l,-.057-c[1]*R*.65],s+[c[0]*R*.70+hul,-.86*l,-.047-c[1]*R*.42],s+[c[0]*R*.42,-l,-.038-c[1]*R*.25]]; L=szabad(F,P,S,None,r,.0012); kp=lambda L:np.stack([L[:,0]-s[0]+1e-4,np.maximum(0,L[:,1]-s[1]+.01),L[:,2]-(s[2]-.050)],1); O2.append(lap_(F,L,w*np.interp(np.linspace(0,1,S),[0,.12,.5,.85,1],[.45,.9,1,.8,.55]),r,LD(lod,3,2),.10,.10,1.,kp))
    cf=halo(O2,F,sima_n=.55,kozep=lambda v:np.stack([v[:,0]-s[0]+1e-4,np.maximum(0,v[:,1]-s[1]+.01),v[:,2]-(s[2]-.050)],1)); q=np.clip((cf.a['q']-.10)*2.4,0,1); cf.w[:]=0; cf.w[:,CSONT.index('copf')]=q; cf.w[:,CSONT.index('fej')]=1-q; lany.t0=t0
    return ossze([al,fej,g,cf])
def no(F,lod=0):   # vállig érő, lágyan hullámos haj, középen-oldalt elválasztva
    r=RK(21); hv=vonal(HV_NO); S=LD(lod,14,8); nx=LD(lod,3,2); O=[]; ny=F.P['nyak'][1]; va=-11*G; ho=ny-.052
    vast=lambda d:.0035+.0065*ssz(2,26,max(0,(np.arcsin(np.clip(d[1],-1,1))-float(hv(np.arctan2(d[0],d[2]))))/G))
    n=LD(lod,120,50)
    for i in range(n):
        reteg=i%3; a=(48+264*((i+r.random())/n))*G; a=(a+np.pi)%(2*np.pi)-np.pi; q=1 if a>0 else -1; aa=abs(a); hh=.006+.0042*reteg+.003*r.random(); el_=ssz(100*G,58*G,aa)   # elöl a haj a választékból az arc mellé hullik
        kez=F.p(va*(1-min(1,aa/2.2))+a*.10,(82-26*el_*r.random()-6*r.random())*G,.010+.0015*reteg); P1=F.p(a*(.56+.06*el_),(56-6*el_)*G,.012+hh); P2=F.p(a*.90,(26-6*el_)*G,.010+hh); P3=F.p(a*(1.0+.10*el_),-4*G,.013+hh); r0=np.array([np.sin(a*(1+.10*el_)),0,np.cos(a*(1+.10*el_))]); y1=ho+.016*(r.random()-.5)+.014*np.cos(a)+.010*reteg-.020*el_*0; dy=y1-P3[1]; hul=.0065*np.array([np.cos(a),0,-np.sin(a)])*(1 if r.random()<.5 else -1); f=r.random()*.4+.8
        P4=P3+r0*(.010-.004*reteg)+[0,dy*.34,0]+hul*f; P5=P3+r0*(.013-.004*reteg)+[0,dy*.62,0]-hul*f; P6=P3+r0*(.010-.003*reteg)+[0,dy*.84,0]+hul*f*.8; P7=P3+r0*(-.004-.003*reteg)+[0,dy*1.0,0]; L=szabad(F,[kez,P1,P2,P3,P4,P5,P6,P7],S,None,r,.0022); kp=lambda L:np.stack([L[:,0]-F.c[0],np.maximum(0,L[:,1]-F.c[1]),L[:,2]-F.c[2]],1); O.append(lap_(F,L,LD(lod,.0270,.0430)*(1+(r.random()-.5)*.35)*np.interp(np.linspace(0,1,S),[0,.12,.5,.85,1],[.55,1,1,.95,.70]),r,nx,.10,0.,.90,kp,csav=(r.random()-.5)*.5))
    # a fejtető a választék két oldalán, hogy sehol ne legyen rés
    irany=lambda d,q:nm((ol(d)*(1 if d[0]>np.sin(va)*np.cos(np.arcsin(np.clip(d[1],-1,1))) else -1))+le_(d)*.55-np.array([0,0,1.])*.25)
    O+=mezo(F,hv,LD(lod,150,55),r,irany,lambda d:.070,lambda d:.0075+vast(d)*.7,LD(lod,.0230,.0370),LD(lod,7,4),nx,szur=lambda d,a,e,rng:e>30*G,q1=.80,margo=3,emel=(.55,.50))
    def suly(h): y=h.v[:,1]; return sima(F.c[1]-.10,ny-.03,y)*.45,'mellkas'
    kpz=lambda v:np.stack([v[:,0]-F.c[0],np.maximum(0,v[:,1]-F.c[1]),v[:,2]-F.c[2]],1); return ossze([alap(F,hv,lambda d:vast(d)*.6,lod),halo(O,F,sima_n=.62,suly=suly,kozep=kpz)])
def szoknyas(F,lod=0):   # laza konty, pár kiszabadult tinccsel
    r=RK(33); hv=vonal(HV_LANY); T=(np.pi,31*G)
    def vast(d): a,e=np.arctan2(d[0],d[2]),np.arcsin(np.clip(d[1],-1,1)); f=max(0,(e-float(hv(a)))/G); return .0032+.0075*ssz(0,26,f)+.0070*ssz(34*G,70*G,e)
    O=hatra(F,hv,T,r,lod,LD(lod,290,150),vast)
    for i in range(LD(lod,28,12)):   # elöl oldalra ívelő lágy tincsek
        b=(8+52*((i+r.random())/LD(lod,28,12)))*G; s_=1 if r.random()<.72 else -1; h=.012+.005*r.random(); P=[F.p(-.16+.05*r.random(),(70-10*r.random())*G,.013),F.p(s_*b*.42-.08,(56+4*r.random())*G,h+.007),F.p(s_*b*.95,(41-3*r.random())*G,h+.004),F.p(s_*(b+20*G),(26-6*r.random())*G,h),F.p(s_*(b*.55+58*G),(10+5*r.random())*G,h-.002)]; S=LD(lod,8,5); L=szabad(F,P,S,None,r,.0015); O.append(lap_(F,L,LD(lod,.0190,.0300)*np.interp(np.linspace(0,1,S),[0,.25,.7,1],[.6,1,1,.9]),r,LD(lod,3,2),.10,0.,.92))
    O+=oldaltincs(F,r,lod,[(62,24,.012,0),(69,6,.014,0),(73,-12,.013,0),(71,-30,.013,-.012)],.0095,2)
    t0=F.p(*T,.013); ki=F.ir(np.pi,24*G); c=t0+ki*.029; x=np.array([1.,0,0]); z=np.cross(x,ki); O2=[]; n=LD(lod,34,12); S=LD(lod,9,5); R=.0415
    for i in range(n):
        a0=2*np.pi*(i+.5*r.random())/n; q=np.linspace(0,1,S); th=a0+q*(1.9+.8*r.random()); ph=np.pi*(.08+.84*q); RR=R*(1+.10*(r.random()-.5)); L=c+RR*(np.sin(ph)[:,None]*(np.cos(th)[:,None]*x+np.sin(th)[:,None]*z)+np.cos(ph)[:,None]*ki*.86); O2.append(lap_(F,L,LD(lod,.0185,.0330)*np.interp(q,[0,.3,.7,1],[.6,1,1,.7]),r,LD(lod,3,2),.12,0.,.62,lambda L:L-c))
    v,t=gomb(c,R*.90); w=np.zeros((len(v),len(CSONT))); w[:,CSONT.index('fej')]=1; n=len(v); mag=H(v,t,w,{'reg':np.full(n,3.),'u':np.zeros(n)+.5,'q':np.full(n,.3),'s':np.full(n,.4),'nn':normal(v,t)}); return ossze([alap(F,hv,lambda d:vast(d)*.5,lod),halo(O,F),mag,halo(O2,F,sima_n=.32,kozep=c)])
HAJAK={'fiu':fiu,'lany':lany,'ferfi':ferfi,'no':no,'szoknyas':szoknyas}
def tavoli(F,k):   # messziről: sima hajtömeg, kevés háromszöggel
    r=RK(3); hv=vonal({'fiu':HV_FIU,'ferfi':HV_FERFI,'no':HV_NO}.get(k,HV_LANY)); hv2=(lambda a:hv(a)-9*G*np.clip(np.cos(a),0,1)) if k in('fiu','lany') else hv; al=RITKIT[0](sapkaalap(F,hv2,.019 if k!='ferfi' else .013),130,nw=.3); al.a['s'][:]=.5; al.a['q'][:]=.6; O=[]
    if k=='lany':
        t0=F.p(np.pi,36*G,.020)
        for i in range(4): t=np.pi/2*i+.4; c=np.array([np.cos(t),np.sin(t),0]); L=szabad(F,[t0+c*[.01,.01,0],t0+c*.03+[0,.0,-.045],t0+c*.03+[0,-.12,-.055],t0+c*.006+[0,-.23,-.04]],5,None,r); O.append(tincs(F,L,.055*np.array([.5,1,1,.7,.3]),None,r,nx=3,gome=lambda L:np.tile(c+[0,.2,-.3],(len(L),1)))+(.5,))
    if k=='no':
        ny=F.P['nyak'][1]
        for a in np.linspace(62,298,9): p=F.p(a*G,16*G,.018); p2=F.p(a*G,-8*G,.020); q=np.array([np.sin(a*G),0,np.cos(a*G)]); L=np.array([F.p(a*G,40*G,.016),p,p2,[p2[0]+q[0]*.006,ny+.03,p2[2]+q[2]*.006],[p2[0]-q[0]*.006,ny-.045,p2[2]-q[2]*.006]]); O.append(tincs(F,L,.086*np.array([.9,1,1,1,.8]),None,r,nx=3,bulge=.12,gome=lambda L:L-F.c*[1,0,1]-np.array([0,1.,0])*L[:,[1]])+(.5,))
    if k=='szoknyas': v,t=gomb(F.p(np.pi,31*G,.013)+F.ir(np.pi,24*G)*.029,.043); w=np.zeros((len(v),len(CSONT))); w[:,CSONT.index('fej')]=1; n=len(v); return ossze([al,H(v,t,w,{'reg':np.full(n,3.),'u':np.zeros(n),'q':np.full(n,.6),'s':np.full(n,.5),'nn':normal(v,t)})])
    return ossze([al]+([halo([o for o in O],F,sima_n=.4)] if O else []))
def gomb(c,r,n=5,m=8):
    V=[c+[0,r,0]]; T=[]
    for i in range(1,n):
        f=np.pi*i/n
        for j in range(m): q=2*np.pi*j/m; V.append(c+r*np.array([np.sin(f)*np.cos(q),np.cos(f),np.sin(f)*np.sin(q)]))
    V.append(c-[0,r,0]); V=np.array(V); z=len(V)-1
    for j in range(m): T.append([0,1+(j+1)%m,1+j]); T.append([z,z-m+j,z-m+(j+1)%m])
    for i in range(n-2):
        for j in range(m): a,b=1+i*m+j,1+i*m+(j+1)%m; T+=[[a,b,a+m],[b,b+m,a+m]]
    T=np.array(T); nn=normal(V,T); T=T if ((V-c)*nn).sum(1).mean()>0 else T[:,::-1]; return V,T
